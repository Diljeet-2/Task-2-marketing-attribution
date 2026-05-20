"""
==============================================================================
TEYZIX CORE - Multi-Touch Marketing Attribution Dashboard
==============================================================================
Main Plotly Dash application entry point.
Initializes the app, loads data, runs models, and launches the dashboard.
==============================================================================
"""

import dash
import dash_bootstrap_components as dbc
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from src.preprocessing import preprocess_pipeline
from src.attribution_models import run_all_models
from src.analysis import (
    compute_channel_roi,
    compute_budget_recommendation,
    compute_journey_insights,
    compute_model_agreement,
    generate_recommendations,
)
from dashboard.layouts import create_layout
from dashboard.callbacks import register_callbacks


def create_app(data_path: str = None) -> dash.Dash:
    """
    Create and configure the Dash application.

    Parameters
    ----------
    data_path : str
        Path to the marketing touchpoints CSV file.

    Returns
    -------
    dash.Dash
        Configured Dash application ready to run.
    """
    if data_path is None:
        data_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "data", "marketing_touchpoints.csv"
        )

    # ── Data Pipeline ──
    print("\n>> Starting TEYZIX CORE Attribution Analytics Engine\n")

    touchpoints_df, journeys_df, validation = preprocess_pipeline(data_path)

    # ── Run Attribution Models ──
    combined_results = run_all_models(touchpoints_df)

    # ── Analysis ──
    roi_df = compute_channel_roi(touchpoints_df, combined_results)
    budget_df = compute_budget_recommendation(roi_df)
    journey_insights = compute_journey_insights(journeys_df)
    model_agreement = compute_model_agreement(combined_results)
    recommendations = generate_recommendations(roi_df, journey_insights, model_agreement)

    print("\n>> Recommendations:")
    for i, rec in enumerate(recommendations, 1):
        print(f"  {i}. {rec}")

    # ── Initialize Dash App ──
    app = dash.Dash(
        __name__,
        external_stylesheets=[
            dbc.themes.DARKLY,
            "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap",
        ],
        title="TEYZIX CORE - Multi-Touch Marketing Attribution Analysis",
        meta_tags=[
            {"name": "viewport", "content": "width=device-width, initial-scale=1"},
            {"name": "description", "content": "Multi-Touch Marketing Attribution Analysis Dashboard by TEYZIX CORE"},
        ],
    )

    app.layout = create_layout()

    register_callbacks(
        app, touchpoints_df, journeys_df, combined_results,
        roi_df, budget_df, journey_insights, recommendations, model_agreement,
    )

    return app


if __name__ == "__main__":
    app = create_app()
    print("\n" + "=" * 60)
    print("  Dashboard running at http://127.0.0.1:8050")
    print("=" * 60 + "\n")
    app.run(debug=True, host="127.0.0.1", port=8050)
