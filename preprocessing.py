"""
==============================================================================
Data Preprocessing Pipeline
==============================================================================
Handles data ingestion, validation, cleaning, and journey construction
for the multi-touch marketing attribution system.
==============================================================================
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict, List
import warnings

warnings.filterwarnings("ignore")


def load_data(filepath: str) -> pd.DataFrame:
    """
    Load the marketing touchpoint dataset from CSV.

    Parameters
    ----------
    filepath : str
        Path to the CSV file.

    Returns
    -------
    pd.DataFrame
        Raw dataframe.
    """
    df = pd.read_csv(filepath)
    print(f"[OK] Loaded {len(df)} rows from {filepath}")
    return df


def validate_data(df: pd.DataFrame) -> Dict[str, any]:
    """
    Run validation checks on the raw data.

    Returns
    -------
    dict
        Validation report with statistics and issues found.
    """
    report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_journeys": df["journey_id"].nunique() if "journey_id" in df.columns else 0,
        "unique_users": df["user_id"].nunique() if "user_id" in df.columns else 0,
        "unique_channels": df["channel"].nunique() if "channel" in df.columns else 0,
        "channel_list": sorted(df["channel"].unique().tolist()) if "channel" in df.columns else [],
        "date_range": None,
        "issues": [],
    }

    # Check required columns
    required_cols = [
        "journey_id", "user_id", "touchpoint_order", "channel",
        "campaign", "timestamp", "cost", "is_conversion", "conversion_value"
    ]
    missing_cols = [c for c in required_cols if c not in df.columns]
    if missing_cols:
        report["issues"].append(f"Missing columns: {missing_cols}")

    # Date range
    if "timestamp" in df.columns:
        try:
            ts = pd.to_datetime(df["timestamp"])
            report["date_range"] = (str(ts.min()), str(ts.max()))
        except Exception:
            report["issues"].append("Could not parse timestamp column")

    # Check for negative costs
    if "cost" in df.columns and (df["cost"] < 0).any():
        report["issues"].append(f"Negative cost values found: {(df['cost'] < 0).sum()} rows")

    print(f"[OK] Validation complete - {len(report['issues'])} issue(s) found")
    return report


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess the raw dataframe.

    Steps:
        1. Remove exact duplicate rows
        2. Parse timestamps
        3. Handle missing values
        4. Fix negative costs
        5. Sort by journey and touchpoint order
        6. Ensure correct data types

    Returns
    -------
    pd.DataFrame
        Cleaned dataframe.
    """
    df = df.copy()

    # 1. Remove duplicates
    before = len(df)
    df.drop_duplicates(inplace=True)
    removed = before - len(df)
    if removed:
        print(f"  -> Removed {removed} duplicate rows")

    # 2. Parse timestamps
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    # 3. Drop rows with null journey_id or user_id (critical fields)
    critical_nulls = df[["journey_id", "user_id", "channel"]].isnull().any(axis=1).sum()
    if critical_nulls:
        df.dropna(subset=["journey_id", "user_id", "channel"], inplace=True)
        print(f"  -> Dropped {critical_nulls} rows with null critical fields")

    # 4. Fill missing costs with channel median
    if df["cost"].isnull().any():
        df["cost"] = df.groupby("channel")["cost"].transform(
            lambda x: x.fillna(x.median())
        )

    # 5. Fix negative costs
    df["cost"] = df["cost"].clip(lower=0)

    # 6. Sort
    df.sort_values(["journey_id", "touchpoint_order"], inplace=True)
    df.reset_index(drop=True, inplace=True)

    # 7. Ensure types
    df["is_conversion"] = df["is_conversion"].astype(int)
    df["conversion_value"] = df["conversion_value"].astype(float)
    df["touchpoint_order"] = df["touchpoint_order"].astype(int)

    print(f"[OK] Cleaning complete - {len(df)} rows retained")
    return df


def build_journeys(df: pd.DataFrame) -> pd.DataFrame:
    """
    Build journey-level summary from touchpoint data.

    Returns
    -------
    pd.DataFrame
        Journey-level dataframe with columns:
        journey_id, user_id, touchpoint_count, channels, channel_sequence,
        total_cost, is_converted, conversion_value, first_touch, last_touch,
        journey_duration_hours
    """
    journeys = df.groupby("journey_id").agg(
        user_id=("user_id", "first"),
        touchpoint_count=("touchpoint_order", "count"),
        channels=("channel", lambda x: list(x)),
        channel_sequence=("channel", lambda x: " -> ".join(x)),
        campaigns=("campaign", lambda x: list(x)),
        total_cost=("cost", "sum"),
        is_converted=("is_conversion", "max"),
        conversion_value=("conversion_value", "sum"),
        first_touch_time=("timestamp", "min"),
        last_touch_time=("timestamp", "max"),
        first_touch_channel=("channel", "first"),
        last_touch_channel=("channel", "last"),
    ).reset_index()

    # Journey duration in hours
    journeys["journey_duration_hours"] = (
        (journeys["last_touch_time"] - journeys["first_touch_time"])
        .dt.total_seconds() / 3600
    ).round(2)

    # Unique channels per journey
    journeys["unique_channels"] = journeys["channels"].apply(lambda x: len(set(x)))

    print(f"[OK] Built {len(journeys)} journeys ({journeys['is_converted'].sum()} converted)")
    return journeys


def get_channel_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Compute basic channel-level statistics."""
    stats = df.groupby("channel").agg(
        total_touchpoints=("touchpoint_order", "count"),
        total_cost=("cost", "sum"),
        conversions=("is_conversion", "sum"),
        total_revenue=("conversion_value", "sum"),
    ).reset_index()

    stats["cost_per_touch"] = (stats["total_cost"] / stats["total_touchpoints"]).round(2)
    stats["conversion_rate"] = (stats["conversions"] / stats["total_touchpoints"] * 100).round(2)
    stats["roi"] = ((stats["total_revenue"] - stats["total_cost"]) / stats["total_cost"] * 100).round(2)

    return stats.sort_values("total_touchpoints", ascending=False)


def preprocess_pipeline(filepath: str) -> Tuple[pd.DataFrame, pd.DataFrame, Dict]:
    """
    Full preprocessing pipeline.

    Returns
    -------
    tuple
        (cleaned_touchpoints_df, journeys_df, validation_report)
    """
    print("=" * 60)
    print("  DATA PREPROCESSING PIPELINE")
    print("=" * 60)

    # 1. Load
    raw_df = load_data(filepath)

    # 2. Validate
    validation = validate_data(raw_df)

    # 3. Clean
    clean_df = clean_data(raw_df)

    # 4. Build journeys
    journeys_df = build_journeys(clean_df)

    print("=" * 60)
    print("  PIPELINE COMPLETE")
    print(f"  Touchpoints: {len(clean_df)} | Journeys: {len(journeys_df)}")
    print(f"  Conversion Rate: {journeys_df['is_converted'].mean()*100:.1f}%")
    print("=" * 60)

    return clean_df, journeys_df, validation
