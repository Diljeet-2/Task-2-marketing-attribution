"""
==============================================================================
TEYZIX CORE - Multi-Touch Marketing Attribution Analysis
==============================================================================
Main entry point. Generates the dataset (if needed), runs the full
preprocessing + attribution pipeline, and launches the interactive dashboard.
==============================================================================
"""

import os
import sys

# Ensure project root is on path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)


def main():
    """Run the complete attribution analytics pipeline."""
    data_path = os.path.join(PROJECT_ROOT, "data", "marketing_touchpoints.csv")

    # Step 1: Generate dataset if it doesn't exist
    if not os.path.exists(data_path):
        print("Dataset not found. Generating synthetic dataset...")
        from data.generate_dataset import generate_dataset
        generate_dataset(data_path)
        print()

    # Step 2: Launch the dashboard (which runs the full pipeline)
    from dashboard.app import create_app

    app = create_app(data_path)

    print("\n" + "=" * 60)
    print("  Dashboard running at http://127.0.0.1:8050")
    print("  Press Ctrl+C to stop")
    print("=" * 60 + "\n")

    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()
