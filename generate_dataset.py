"""
==============================================================================
SYNTHETIC DATASET GENERATOR — Multi-Touch Marketing Attribution
==============================================================================
IMPORTANT: This dataset is SYNTHETICALLY GENERATED for the TEYZIX CORE
Multi-Touch Marketing Attribution Analysis task. It is NOT sourced from any
real-world data. All user IDs, journey sequences, timestamps, campaigns,
and conversion values are artificially created.

Label: SYNTHETIC DATA
==============================================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import random

# Reproducibility
np.random.seed(42)
random.seed(42)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
CHANNELS = [
    "Organic Search",
    "Paid Search",
    "Social Media",
    "Email Marketing",
    "Display Ads",
    "Referral",
    "Direct",
]

CAMPAIGNS = {
    "Organic Search": ["SEO_Brand", "SEO_NonBrand", "SEO_Blog"],
    "Paid Search": ["PPC_Brand", "PPC_Generic", "PPC_Retarget"],
    "Social Media": ["FB_Awareness", "IG_Engagement", "LinkedIn_LeadGen", "Twitter_Promo"],
    "Email Marketing": ["Newsletter_Weekly", "Drip_Onboarding", "Promo_Seasonal", "Winback"],
    "Display Ads": ["Banner_Retarget", "Banner_Prospecting", "Native_Content"],
    "Referral": ["Partner_A", "Partner_B", "Affiliate_Network"],
    "Direct": ["Direct_Visit"],
}

CHANNEL_WEIGHTS = {
    "Organic Search": 0.22,
    "Paid Search": 0.18,
    "Social Media": 0.20,
    "Email Marketing": 0.12,
    "Display Ads": 0.10,
    "Referral": 0.10,
    "Direct": 0.08,
}

# Cost-per-click / cost-per-impression approximations (for ROI calculation)
CHANNEL_COST_PER_TOUCH = {
    "Organic Search": 0.50,
    "Paid Search": 2.80,
    "Social Media": 1.20,
    "Email Marketing": 0.30,
    "Display Ads": 0.90,
    "Referral": 1.50,
    "Direct": 0.10,
}

NUM_USERS = 3000
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 12, 31)


def _random_timestamp(start: datetime, end: datetime) -> datetime:
    """Generate a random timestamp between start and end."""
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return start + timedelta(seconds=random_seconds)


def generate_dataset(output_path: str = None) -> pd.DataFrame:
    """
    Generate a realistic multi-touch marketing journey dataset.

    Returns a DataFrame with columns:
        journey_id, user_id, touchpoint_order, channel, campaign,
        timestamp, cost, is_conversion, conversion_value
    """
    records = []
    journey_id = 0

    channel_list = list(CHANNEL_WEIGHTS.keys())
    channel_probs = list(CHANNEL_WEIGHTS.values())

    for user_idx in range(1, NUM_USERS + 1):
        user_id = f"U{user_idx:05d}"

        # Number of journeys per user (1-3)
        n_journeys = np.random.choice([1, 2, 3], p=[0.55, 0.30, 0.15])

        for _ in range(n_journeys):
            journey_id += 1
            jid = f"J{journey_id:06d}"

            # Number of touchpoints in this journey (1-8)
            n_touchpoints = np.random.choice(
                range(1, 9), p=[0.05, 0.12, 0.20, 0.25, 0.18, 0.10, 0.06, 0.04]
            )

            # Generate sorted timestamps for touchpoints
            journey_start = _random_timestamp(START_DATE, END_DATE - timedelta(days=30))
            timestamps = sorted(
                [journey_start + timedelta(hours=random.randint(1, 720)) for _ in range(n_touchpoints)]
            )

            # Select channels for this journey
            channels = np.random.choice(channel_list, size=n_touchpoints, p=channel_probs)

            # Conversion probability increases with more touchpoints
            base_conv_prob = 0.10
            conv_prob = min(base_conv_prob + (n_touchpoints * 0.06), 0.65)
            is_converted = np.random.random() < conv_prob

            for tp_order, (ch, ts) in enumerate(zip(channels, timestamps), start=1):
                campaign = random.choice(CAMPAIGNS[ch])
                cost = round(CHANNEL_COST_PER_TOUCH[ch] * (1 + np.random.normal(0, 0.3)), 2)
                cost = max(cost, 0.01)

                # Conversion only on last touchpoint if the journey converts
                is_conv = 1 if (is_converted and tp_order == n_touchpoints) else 0
                conv_value = round(np.random.uniform(50, 500), 2) if is_conv else 0.0

                records.append({
                    "journey_id": jid,
                    "user_id": user_id,
                    "touchpoint_order": tp_order,
                    "channel": ch,
                    "campaign": campaign,
                    "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "cost": cost,
                    "is_conversion": is_conv,
                    "conversion_value": conv_value,
                })

    df = pd.DataFrame(records)

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"[OK] Synthetic dataset saved -> {output_path}  ({len(df)} rows, {journey_id} journeys)")

    return df


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "marketing_touchpoints.csv")
    generate_dataset(out)
