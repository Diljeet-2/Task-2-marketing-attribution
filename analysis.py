"""
==============================================================================
Analysis & Insights Engine
==============================================================================
Generates comparative analysis, budget optimization recommendations,
and actionable insights from attribution model results.
==============================================================================
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple


def compute_channel_roi(touchpoints_df: pd.DataFrame, attribution_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute ROI per channel per attribution model.
    ROI = (Attributed Revenue - Channel Cost) / Channel Cost * 100
    """
    channel_costs = touchpoints_df.groupby("channel")["cost"].sum().reset_index()
    channel_costs.columns = ["channel", "total_cost"]

    merged = attribution_df.merge(channel_costs, on="channel", how="left")
    merged["roi_pct"] = ((merged["attributed_revenue"] - merged["total_cost"]) / merged["total_cost"] * 100).round(2)
    merged["cost_per_conversion"] = (merged["total_cost"] / merged["attributed_conversions"]).round(2)
    return merged


def compute_budget_recommendation(roi_df: pd.DataFrame, total_budget: float = None) -> pd.DataFrame:
    """
    Generate budget allocation recommendations based on Time-Decay ROI.
    Channels with higher ROI get proportionally more budget.
    """
    # Use Time-Decay model as the primary basis for recommendations
    td = roi_df[roi_df["model"] == "Time-Decay"].copy()

    if td.empty:
        td = roi_df[roi_df["model"] == "Linear"].copy()

    if total_budget is None:
        total_budget = td["total_cost"].sum()

    # Score based on ROI (normalize positive ROIs)
    td["roi_score"] = td["roi_pct"].clip(lower=0)
    td["roi_score"] = td["roi_score"] / td["roi_score"].sum()

    # Score based on conversion efficiency
    td["conv_score"] = td["attributed_conversions"] / td["attributed_conversions"].sum()

    # Blended score (60% ROI, 40% conversion volume)
    td["blended_score"] = 0.6 * td["roi_score"] + 0.4 * td["conv_score"]
    td["blended_score"] = td["blended_score"] / td["blended_score"].sum()

    td["recommended_budget"] = (td["blended_score"] * total_budget).round(2)
    td["budget_change_pct"] = ((td["recommended_budget"] - td["total_cost"]) / td["total_cost"] * 100).round(1)

    return td[["channel", "total_cost", "recommended_budget", "budget_change_pct", "roi_pct", "blended_score"]]


def compute_journey_insights(journeys_df: pd.DataFrame) -> Dict:
    """Compute journey-level insights."""
    converted = journeys_df[journeys_df["is_converted"] == 1]
    non_converted = journeys_df[journeys_df["is_converted"] == 0]

    insights = {
        "total_journeys": len(journeys_df),
        "converted_journeys": len(converted),
        "non_converted_journeys": len(non_converted),
        "overall_conversion_rate": round(len(converted) / len(journeys_df) * 100, 2),
        "avg_touchpoints_converted": round(converted["touchpoint_count"].mean(), 2),
        "avg_touchpoints_non_converted": round(non_converted["touchpoint_count"].mean(), 2),
        "avg_journey_duration_hours": round(converted["journey_duration_hours"].mean(), 2),
        "avg_conversion_value": round(converted["conversion_value"].mean(), 2),
        "total_revenue": round(converted["conversion_value"].sum(), 2),
        "total_cost": round(journeys_df["total_cost"].sum(), 2),
    }
    insights["overall_roi_pct"] = round(
        (insights["total_revenue"] - insights["total_cost"]) / insights["total_cost"] * 100, 2
    )

    # Top converting channel sequences
    if len(converted) > 0:
        top_sequences = (
            converted.groupby("channel_sequence")
            .agg(count=("journey_id", "count"), avg_value=("conversion_value", "mean"))
            .sort_values("count", ascending=False)
            .head(10)
            .reset_index()
        )
        insights["top_converting_sequences"] = top_sequences.to_dict("records")

    return insights


def compute_model_agreement(combined_results: pd.DataFrame) -> pd.DataFrame:
    """Analyze how much models agree on channel importance rankings."""
    rankings = combined_results.copy()
    rankings["rank"] = rankings.groupby("model")["attributed_conversions"].rank(
        ascending=False, method="min"
    ).astype(int)

    pivot = rankings.pivot_table(index="channel", columns="model", values="rank", aggfunc="first")
    pivot["avg_rank"] = pivot.mean(axis=1).round(2)
    pivot["rank_std"] = pivot.drop(columns=["avg_rank"], errors="ignore").std(axis=1).round(2)
    pivot = pivot.sort_values("avg_rank")
    return pivot


def generate_recommendations(
    roi_df: pd.DataFrame, journey_insights: Dict, model_agreement: pd.DataFrame
) -> List[str]:
    """Generate actionable text recommendations."""
    recs = []

    # 1. Top performing channel
    td_roi = roi_df[roi_df["model"] == "Time-Decay"].sort_values("roi_pct", ascending=False)
    if not td_roi.empty:
        top_ch = td_roi.iloc[0]
        recs.append(
            f"INCREASE INVESTMENT in {top_ch['channel']}: Highest ROI at {top_ch['roi_pct']:.1f}% "
            f"with {top_ch['attributed_conversions']:.0f} attributed conversions."
        )

    # 2. Worst performing channel
    if not td_roi.empty:
        worst_ch = td_roi.iloc[-1]
        recs.append(
            f"REVIEW SPENDING on {worst_ch['channel']}: Lowest ROI at {worst_ch['roi_pct']:.1f}%. "
            f"Consider reallocating budget to higher-performing channels."
        )

    # 3. Journey length insight
    avg_tp = journey_insights.get("avg_touchpoints_converted", 0)
    recs.append(
        f"OPTIMIZE for {avg_tp:.1f}-touchpoint journeys: Converting users average {avg_tp:.1f} "
        f"touchpoints before conversion. Design campaigns that nurture through this journey length."
    )

    # 4. Model disagreement
    high_var = model_agreement[model_agreement["rank_std"] > 1.5]
    if not high_var.empty:
        channels = ", ".join(high_var.index.tolist())
        recs.append(
            f"INVESTIGATE attribution for: {channels}. These channels show high variability "
            f"across models, suggesting their role differs based on position in the journey."
        )

    # 5. Conversion rate
    conv_rate = journey_insights.get("overall_conversion_rate", 0)
    recs.append(
        f"OVERALL CONVERSION RATE: {conv_rate:.1f}%. "
        f"Focus on retargeting non-converting journeys through high-ROI channels."
    )

    return recs
