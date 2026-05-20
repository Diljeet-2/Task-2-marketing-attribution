"""
==============================================================================
Attribution Models
==============================================================================
Implements four multi-touch marketing attribution models:
    1. First-Touch Attribution
    2. Last-Touch Attribution
    3. Linear Attribution
    4. Time-Decay Attribution
==============================================================================
"""

import pandas as pd
import numpy as np
from typing import Dict


def first_touch_attribution(touchpoints_df: pd.DataFrame) -> pd.DataFrame:
    """First-Touch: 100% credit to the first touchpoint in converting journeys."""
    converting = touchpoints_df.groupby("journey_id").filter(
        lambda x: x["is_conversion"].max() == 1
    )
    conv_values = converting.groupby("journey_id")["conversion_value"].sum().reset_index()
    conv_values.columns = ["journey_id", "journey_conversion_value"]

    first_touches = converting.sort_values(["journey_id", "touchpoint_order"]).groupby(
        "journey_id"
    ).first().reset_index()
    first_touches = first_touches.merge(conv_values, on="journey_id")

    result = first_touches.groupby("channel").agg(
        attributed_conversions=("journey_id", "count"),
        attributed_revenue=("journey_conversion_value", "sum"),
    ).reset_index()
    result["model"] = "First-Touch"
    return result


def last_touch_attribution(touchpoints_df: pd.DataFrame) -> pd.DataFrame:
    """Last-Touch: 100% credit to the last touchpoint in converting journeys."""
    converting = touchpoints_df.groupby("journey_id").filter(
        lambda x: x["is_conversion"].max() == 1
    )
    conv_values = converting.groupby("journey_id")["conversion_value"].sum().reset_index()
    conv_values.columns = ["journey_id", "journey_conversion_value"]

    last_touches = converting.sort_values(["journey_id", "touchpoint_order"]).groupby(
        "journey_id"
    ).last().reset_index()
    last_touches = last_touches.merge(conv_values, on="journey_id")

    result = last_touches.groupby("channel").agg(
        attributed_conversions=("journey_id", "count"),
        attributed_revenue=("journey_conversion_value", "sum"),
    ).reset_index()
    result["model"] = "Last-Touch"
    return result


def linear_attribution(touchpoints_df: pd.DataFrame) -> pd.DataFrame:
    """Linear: Equal credit distributed among all touchpoints in converting journeys."""
    converting = touchpoints_df.groupby("journey_id").filter(
        lambda x: x["is_conversion"].max() == 1
    )
    conv_values = converting.groupby("journey_id")["conversion_value"].sum().reset_index()
    conv_values.columns = ["journey_id", "journey_conversion_value"]

    tp_counts = converting.groupby("journey_id")["touchpoint_order"].count().reset_index()
    tp_counts.columns = ["journey_id", "tp_count"]

    converting = converting.merge(conv_values, on="journey_id")
    converting = converting.merge(tp_counts, on="journey_id")

    converting["weight"] = 1.0 / converting["tp_count"]
    converting["weighted_conversion"] = converting["weight"]
    converting["weighted_revenue"] = converting["journey_conversion_value"] * converting["weight"]

    result = converting.groupby("channel").agg(
        attributed_conversions=("weighted_conversion", "sum"),
        attributed_revenue=("weighted_revenue", "sum"),
    ).reset_index()
    result["model"] = "Linear"
    return result


def time_decay_attribution(touchpoints_df: pd.DataFrame, half_life_hours: float = 168.0) -> pd.DataFrame:
    """Time-Decay: Exponentially increasing credit closer to conversion (7-day half-life)."""
    converting = touchpoints_df.groupby("journey_id").filter(
        lambda x: x["is_conversion"].max() == 1
    ).copy()

    conv_values = converting.groupby("journey_id")["conversion_value"].sum().reset_index()
    conv_values.columns = ["journey_id", "journey_conversion_value"]
    converting = converting.merge(conv_values, on="journey_id")

    conversion_times = converting.groupby("journey_id")["timestamp"].max().reset_index()
    conversion_times.columns = ["journey_id", "conversion_time"]
    converting = converting.merge(conversion_times, on="journey_id")

    converting["hours_before_conv"] = (
        (converting["conversion_time"] - converting["timestamp"]).dt.total_seconds() / 3600
    )

    decay_constant = np.log(2) / half_life_hours
    converting["raw_weight"] = np.exp(-decay_constant * converting["hours_before_conv"])

    journey_weight_sums = converting.groupby("journey_id")["raw_weight"].sum().reset_index()
    journey_weight_sums.columns = ["journey_id", "weight_sum"]
    converting = converting.merge(journey_weight_sums, on="journey_id")

    converting["weight"] = converting["raw_weight"] / converting["weight_sum"]
    converting["weighted_conversion"] = converting["weight"]
    converting["weighted_revenue"] = converting["journey_conversion_value"] * converting["weight"]

    result = converting.groupby("channel").agg(
        attributed_conversions=("weighted_conversion", "sum"),
        attributed_revenue=("weighted_revenue", "sum"),
    ).reset_index()
    result["model"] = "Time-Decay"
    return result


def markov_chain_attribution(touchpoints_df: pd.DataFrame) -> pd.DataFrame:
    """Markov Chain: Models transition probabilities to calculate removal effects."""
    journeys = touchpoints_df.sort_values(["journey_id", "touchpoint_order"]).groupby("journey_id").agg(
        channels=("channel", list),
        is_converted=("is_conversion", "max"),
        journey_conversion_value=("conversion_value", "sum")
    ).reset_index()

    transitions = {}
    channels_set = set()
    
    for _, row in journeys.iterrows():
        seq = ["(Start)"] + row["channels"]
        if row["is_converted"] == 1:
            seq.append("(Conversion)")
        else:
            seq.append("(Null)")
            
        for ch in row["channels"]:
            channels_set.add(ch)
            
        for i in range(len(seq) - 1):
            curr_state = seq[i]
            next_state = seq[i+1]
            if curr_state not in transitions:
                transitions[curr_state] = {}
            if next_state not in transitions[curr_state]:
                transitions[curr_state][next_state] = 0
            transitions[curr_state][next_state] += 1

    states = ["(Start)", "(Conversion)", "(Null)"] + list(channels_set)
    state_to_idx = {s: i for i, s in enumerate(states)}
    n_states = len(states)
    
    P = np.zeros((n_states, n_states))
    for curr_state, next_states in transitions.items():
        total_transitions = sum(next_states.values())
        if total_transitions > 0:
            for next_state, count in next_states.items():
                P[state_to_idx[curr_state], state_to_idx[next_state]] = count / total_transitions
                
    P[state_to_idx["(Conversion)"], state_to_idx["(Conversion)"]] = 1.0
    P[state_to_idx["(Null)"], state_to_idx["(Null)"]] = 1.0
    
    def get_conversion_prob(trans_matrix):
        P_n = np.linalg.matrix_power(trans_matrix, 50)
        return P_n[state_to_idx["(Start)"], state_to_idx["(Conversion)"]]

    base_prob = get_conversion_prob(P)
    
    removal_effects = {}
    for channel in channels_set:
        P_removal = P.copy()
        ch_idx = state_to_idx[channel]
        P_removal[ch_idx, :] = 0.0
        P_removal[ch_idx, state_to_idx["(Null)"]] = 1.0
        
        prob_after = get_conversion_prob(P_removal)
        removal_effect = 1 - (prob_after / base_prob) if base_prob > 0 else 0
        removal_effects[channel] = max(0, removal_effect)
        
    total_removal = sum(removal_effects.values())
    if total_removal == 0:
        weights = {ch: 1.0/len(channels_set) for ch in channels_set}
    else:
        weights = {ch: re / total_removal for ch, re in removal_effects.items()}
        
    total_conversions = journeys["is_converted"].sum()
    total_revenue = journeys.loc[journeys["is_converted"] == 1, "journey_conversion_value"].sum()
    
    results = []
    for ch in channels_set:
        results.append({
            "channel": ch,
            "attributed_conversions": total_conversions * weights[ch],
            "attributed_revenue": total_revenue * weights[ch],
            "model": "Markov Chain"
        })
        
    return pd.DataFrame(results)


def run_all_models(touchpoints_df: pd.DataFrame) -> pd.DataFrame:
    """Run all four attribution models and return combined results."""
    print("\n" + "=" * 60)
    print("  RUNNING ATTRIBUTION MODELS")
    print("=" * 60)

    models = [
        ("First-Touch", first_touch_attribution),
        ("Last-Touch", last_touch_attribution),
        ("Linear", linear_attribution),
        ("Time-Decay", time_decay_attribution),
        ("Markov Chain", markov_chain_attribution),
    ]

    results = []
    for name, func in models:
        result = func(touchpoints_df)
        results.append(result)
        total_conv = result["attributed_conversions"].sum()
        total_rev = result["attributed_revenue"].sum()
        print(f"  [+] {name:15s} -> {total_conv:8.1f} conversions, ${total_rev:10,.2f} revenue")

    combined = pd.concat(results, ignore_index=True)
    combined["attributed_conversions"] = combined["attributed_conversions"].round(4)
    combined["attributed_revenue"] = combined["attributed_revenue"].round(2)

    print("=" * 60)
    return combined


def get_model_comparison(combined_results: pd.DataFrame):
    """Create pivot tables comparing channel attribution across models."""
    pivot_conv = combined_results.pivot_table(
        index="channel", columns="model",
        values="attributed_conversions", aggfunc="sum", fill_value=0,
    )
    pivot_rev = combined_results.pivot_table(
        index="channel", columns="model",
        values="attributed_revenue", aggfunc="sum", fill_value=0,
    )
    return pivot_conv, pivot_rev


def get_channel_rankings(combined_results: pd.DataFrame) -> pd.DataFrame:
    """Rank channels by attributed conversions for each model."""
    rankings = combined_results.copy()
    rankings["rank"] = rankings.groupby("model")["attributed_conversions"].rank(
        ascending=False, method="min"
    )
    return rankings.sort_values(["model", "rank"])
