"""Test script to run the full pipeline and print results."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.preprocessing import preprocess_pipeline
from src.attribution_models import run_all_models, get_model_comparison, get_channel_rankings
from src.analysis import (
    compute_channel_roi, compute_budget_recommendation,
    compute_journey_insights, compute_model_agreement, generate_recommendations
)

tp, journeys, val = preprocess_pipeline("data/marketing_touchpoints.csv")
combined = run_all_models(tp)
roi = compute_channel_roi(tp, combined)
budget = compute_budget_recommendation(roi)
ji = compute_journey_insights(journeys)
ma = compute_model_agreement(combined)
recs = generate_recommendations(roi, ji, ma)

print("\n=== JOURNEY INSIGHTS ===")
for k, v in ji.items():
    if k != "top_converting_sequences":
        print("  {}: {}".format(k, v))

print("\n=== BUDGET RECOMMENDATIONS ===")
print(budget.to_string())

print("\n=== MODEL AGREEMENT (Channel Rankings) ===")
print(ma.to_string())

print("\n=== RECOMMENDATIONS ===")
for i, r in enumerate(recs, 1):
    print("  {}. {}".format(i, r))

print("\n=== ROI BY CHANNEL (Time-Decay) ===")
td = roi[roi["model"] == "Time-Decay"][["channel", "attributed_conversions", "attributed_revenue", "total_cost", "roi_pct", "cost_per_conversion"]]
print(td.to_string())

print("\n=== TOP CONVERTING SEQUENCES ===")
if "top_converting_sequences" in ji:
    for s in ji["top_converting_sequences"][:7]:
        print("  {} | count={} | avg_val={:.2f}".format(s["channel_sequence"], s["count"], s["avg_value"]))

print("\n=== PIVOT: Conversions by Channel x Model ===")
pivot_conv, pivot_rev = get_model_comparison(combined)
print(pivot_conv.round(2).to_string())

print("\n[DONE] Pipeline test complete.")
