"""
==============================================================================
Utility Functions
==============================================================================
"""

import pandas as pd
import numpy as np


def format_currency(value: float) -> str:
    """Format a number as currency."""
    if abs(value) >= 1_000_000:
        return f"${value/1_000_000:,.1f}M"
    elif abs(value) >= 1_000:
        return f"${value/1_000:,.1f}K"
    return f"${value:,.2f}"


def format_percentage(value: float) -> str:
    """Format a number as a percentage."""
    return f"{value:+.1f}%" if value != 0 else "0.0%"


def format_number(value: float) -> str:
    """Format a large number with K/M suffix."""
    if abs(value) >= 1_000_000:
        return f"{value/1_000_000:,.1f}M"
    elif abs(value) >= 1_000:
        return f"{value/1_000:,.1f}K"
    return f"{value:,.0f}"


CHANNEL_COLORS = {
    "Organic Search": "#10B981",
    "Paid Search": "#3B82F6",
    "Social Media": "#8B5CF6",
    "Email Marketing": "#F59E0B",
    "Display Ads": "#EF4444",
    "Referral": "#06B6D4",
    "Direct": "#6366F1",
}

MODEL_COLORS = {
    "First-Touch": "#3B82F6",
    "Last-Touch": "#EF4444",
    "Linear": "#10B981",
    "Time-Decay": "#F59E0B",
    "Markov Chain": "#EC4899",
}
