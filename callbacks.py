"""
==============================================================================
Plotly Dash Dashboard — Callbacks
==============================================================================
Interactive callback logic for the attribution analytics dashboard.
==============================================================================
"""

import dash
from dash import html, Input, Output, callback
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.utils import CHANNEL_COLORS, MODEL_COLORS, format_currency, format_number


# ── Shared Plotly layout ──
PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="rgba(255,255,255,0.8)", size=12),
    margin=dict(l=40, r=20, t=30, b=40),
    legend=dict(
        bgcolor="rgba(0,0,0,0)", borderwidth=0,
        font=dict(size=11, color="rgba(255,255,255,0.7)"),
    ),
)


def register_callbacks(app, touchpoints_df, journeys_df, combined_results, roi_df, budget_df, journey_insights, recommendations, model_agreement):
    """Register all dashboard callbacks."""

    @app.callback(
        [
            Output("kpi-journeys", "children"),
            Output("kpi-conversions", "children"),
            Output("kpi-conv-rate", "children"),
            Output("kpi-revenue", "children"),
            Output("kpi-cost", "children"),
            Output("kpi-roi", "children"),
            Output("header-stats", "children"),
            Output("channel-filter", "options"),
        ],
        Input("model-selector", "value"),
    )
    def update_kpis(model):
        ji = journey_insights
        channels = sorted(touchpoints_df["channel"].unique().tolist())
        ch_options = [{"label": c, "value": c} for c in channels]

        return (
            format_number(ji["total_journeys"]),
            format_number(ji["converted_journeys"]),
            f"{ji['overall_conversion_rate']:.1f}%",
            format_currency(ji["total_revenue"]),
            format_currency(ji["total_cost"]),
            f"{ji['overall_roi_pct']:+.1f}%",
            [
                html.Div(f"📅 Dataset Period"),
                html.Div(f"👥 {ji['total_journeys']:,} journeys analyzed"),
                html.Div(f"📊 5 attribution models"),
            ],
            ch_options,
        )

    @app.callback(
        Output("chart-model-comparison", "figure"),
        [Input("model-selector", "value"), Input("channel-filter", "value"), Input("metric-selector", "value")],
    )
    def update_model_comparison(model, channels, metric):
        df = combined_results.copy()
        if model != "All":
            df = df[df["model"] == model]
        if channels:
            df = df[df["channel"].isin(channels)]

        metric_label = "Attributed Conversions" if metric == "attributed_conversions" else "Attributed Revenue ($)"

        fig = go.Figure()
        models_to_show = df["model"].unique()
        for m in ["First-Touch", "Last-Touch", "Linear", "Time-Decay", "Markov Chain"]:
            if m not in models_to_show:
                continue
            mdf = df[df["model"] == m].sort_values("channel")
            fig.add_trace(go.Bar(
                name=m, x=mdf["channel"], y=mdf[metric],
                marker_color=MODEL_COLORS.get(m, "#888"),
                marker_line=dict(width=0),
                opacity=0.9,
            ))

        fig.update_layout(
            **PLOT_LAYOUT,
            barmode="group",
            xaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickangle=-25),
            yaxis=dict(title=metric_label, gridcolor="rgba(255,255,255,0.04)"),
            height=380,
        )
        return fig

    @app.callback(
        Output("chart-channel-pie", "figure"),
        [Input("model-selector", "value"), Input("channel-filter", "value"), Input("metric-selector", "value")],
    )
    def update_channel_pie(model, channels, metric):
        df = combined_results.copy()
        selected_model = model if model != "All" else "Time-Decay"
        df = df[df["model"] == selected_model]
        if channels:
            df = df[df["channel"].isin(channels)]

        colors = [CHANNEL_COLORS.get(c, "#888") for c in df["channel"]]

        fig = go.Figure(go.Pie(
            labels=df["channel"], values=df[metric],
            marker=dict(colors=colors, line=dict(color="rgba(10,10,26,1)", width=2)),
            textinfo="percent+label", textfont=dict(size=11),
            hole=0.45,
        ))
        fig.update_layout(**PLOT_LAYOUT, height=380, showlegend=False)
        fig.add_annotation(
            text=f"<b>{selected_model}</b>", showarrow=False,
            font=dict(size=13, color="rgba(255,255,255,0.6)"),
        )
        return fig

    @app.callback(
        Output("chart-roi-heatmap", "figure"),
        [Input("channel-filter", "value")],
    )
    def update_roi_heatmap(channels):
        df = roi_df.copy()
        if channels:
            df = df[df["channel"].isin(channels)]

        pivot = df.pivot_table(index="channel", columns="model", values="roi_pct", aggfunc="first")
        # Reorder columns
        col_order = [c for c in ["First-Touch", "Last-Touch", "Linear", "Time-Decay", "Markov Chain"] if c in pivot.columns]
        pivot = pivot[col_order]

        fig = go.Figure(go.Heatmap(
            z=pivot.values, x=pivot.columns, y=pivot.index,
            colorscale=[[0, "#1E1B4B"], [0.5, "#4338CA"], [1, "#A78BFA"]],
            text=np.round(pivot.values, 1), texttemplate="%{text}%",
            textfont=dict(size=12, color="white"),
            hovertemplate="Channel: %{y}<br>Model: %{x}<br>ROI: %{z:.1f}%<extra></extra>",
        ))
        fig.update_layout(**PLOT_LAYOUT, height=380,
                          xaxis=dict(side="bottom"), yaxis=dict(autorange="reversed"))
        return fig

    @app.callback(
        Output("chart-touchpoint-dist", "figure"),
        Input("model-selector", "value"),
    )
    def update_touchpoint_dist(model):
        converted = journeys_df[journeys_df["is_converted"] == 1]
        non_converted = journeys_df[journeys_df["is_converted"] == 0]

        conv_counts = converted["touchpoint_count"].value_counts().sort_index()
        non_conv_counts = non_converted["touchpoint_count"].value_counts().sort_index()

        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Converted", x=conv_counts.index, y=conv_counts.values,
            marker_color="#10B981", opacity=0.85,
        ))
        fig.add_trace(go.Bar(
            name="Not Converted", x=non_conv_counts.index, y=non_conv_counts.values,
            marker_color="#EF4444", opacity=0.6,
        ))
        fig.update_layout(
            **PLOT_LAYOUT, barmode="group", height=380,
            xaxis=dict(title="Touchpoints per Journey", gridcolor="rgba(255,255,255,0.04)"),
            yaxis=dict(title="Journey Count", gridcolor="rgba(255,255,255,0.04)"),
        )
        return fig

    @app.callback(
        Output("chart-budget", "figure"),
        Input("channel-filter", "value"),
    )
    def update_budget_chart(channels):
        df = budget_df.copy()
        if channels:
            df = df[df["channel"].isin(channels)]

        df = df.sort_values("recommended_budget", ascending=True)

        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Current Budget", y=df["channel"], x=df["total_cost"],
            orientation="h", marker_color="rgba(239,68,68,0.7)",
            marker_line=dict(width=0),
        ))
        fig.add_trace(go.Bar(
            name="Recommended", y=df["channel"], x=df["recommended_budget"],
            orientation="h", marker_color="rgba(16,185,129,0.8)",
            marker_line=dict(width=0),
        ))
        fig.update_layout(
            **PLOT_LAYOUT, barmode="group", height=380,
            xaxis=dict(title="Budget ($)", gridcolor="rgba(255,255,255,0.04)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.04)"),
        )
        return fig

    @app.callback(
        Output("chart-rank-stability", "figure"),
        Input("channel-filter", "value"),
    )
    def update_rank_stability(channels):
        df = model_agreement.copy()
        if channels:
            df = df[df.index.isin(channels)]

        models_cols = [c for c in df.columns if c in ["First-Touch", "Last-Touch", "Linear", "Time-Decay", "Markov Chain"]]

        fig = go.Figure()
        colors = list(MODEL_COLORS.values())
        for i, m in enumerate(models_cols):
            fig.add_trace(go.Scatter(
                x=df.index, y=df[m], name=m, mode="lines+markers",
                line=dict(color=colors[i % len(colors)], width=2),
                marker=dict(size=8),
            ))

        fig.update_layout(
            **PLOT_LAYOUT, height=380,
            xaxis=dict(tickangle=-25, gridcolor="rgba(255,255,255,0.04)"),
            yaxis=dict(title="Rank (1=Best)", autorange="reversed",
                       gridcolor="rgba(255,255,255,0.04)"),
        )
        return fig

    @app.callback(
        Output("chart-sankey", "figure"),
        Input("model-selector", "value"),
    )
    def update_sankey(model):
        converted = journeys_df[journeys_df["is_converted"] == 1].copy()

        # Build flows from touchpoint position 1->2, 2->3, 3->4 (top sequences)
        all_channels = sorted(touchpoints_df["channel"].unique())
        max_steps = min(4, converted["touchpoint_count"].max())

        labels = []
        for step in range(1, max_steps + 1):
            for ch in all_channels:
                labels.append(f"Step {step}: {ch}")

        label_idx = {l: i for i, l in enumerate(labels)}
        sources, targets, values, link_colors = [], [], [], []

        for step in range(1, max_steps):
            for _, row in converted.iterrows():
                chs = row["channels"]
                if len(chs) > step:
                    src = f"Step {step}: {chs[step-1]}"
                    tgt = f"Step {step+1}: {chs[step]}"
                    if src in label_idx and tgt in label_idx:
                        sources.append(label_idx[src])
                        targets.append(label_idx[tgt])
                        values.append(1)
                        link_colors.append(
                            CHANNEL_COLORS.get(chs[step-1], "rgba(128,128,128,0.3)").replace(")", ",0.3)").replace("rgb", "rgba") if "rgba" not in CHANNEL_COLORS.get(chs[step-1], "") else CHANNEL_COLORS.get(chs[step-1], "rgba(128,128,128,0.3)")
                        )

        # Aggregate duplicate flows
        flow_map = {}
        for s, t, v, c in zip(sources, targets, values, link_colors):
            key = (s, t)
            if key in flow_map:
                flow_map[key] = (flow_map[key][0] + v, c)
            else:
                flow_map[key] = (v, c)

        agg_sources = [k[0] for k in flow_map]
        agg_targets = [k[1] for k in flow_map]
        agg_values = [v[0] for v in flow_map.values()]
        agg_colors = [v[1] for v in flow_map.values()]

        # Filter to top flows for clarity
        if len(agg_values) > 60:
            threshold = sorted(agg_values, reverse=True)[59]
            filtered = [(s, t, v, c) for s, t, v, c in zip(agg_sources, agg_targets, agg_values, agg_colors) if v >= threshold]
            agg_sources = [x[0] for x in filtered]
            agg_targets = [x[1] for x in filtered]
            agg_values = [x[2] for x in filtered]
            agg_colors = [x[3] for x in filtered]

        node_colors = []
        for l in labels:
            ch = l.split(": ", 1)[1] if ": " in l else ""
            node_colors.append(CHANNEL_COLORS.get(ch, "#888"))

        fig = go.Figure(go.Sankey(
            node=dict(
                label=labels, color=node_colors,
                pad=15, thickness=20,
                line=dict(color="rgba(255,255,255,0.1)", width=0.5),
            ),
            link=dict(
                source=agg_sources, target=agg_targets,
                value=agg_values, color=agg_colors,
            ),
        ))
        fig.update_layout(**PLOT_LAYOUT, height=430)
        return fig

    @app.callback(
        Output("insights-container", "children"),
        Input("model-selector", "value"),
    )
    def update_insights(model):
        insight_cards = []
        icons = ["🎯", "⚠️", "🔄", "🔍", "📊"]
        colors = ["#10B981", "#EF4444", "#3B82F6", "#F59E0B", "#8B5CF6"]

        for i, rec in enumerate(recommendations):
            insight_cards.append(
                html.Div([
                    html.Div([
                        html.Span(icons[i % len(icons)], style={"fontSize": "20px", "marginRight": "12px"}),
                        html.Span(rec, style={"color": "rgba(255,255,255,0.85)", "fontSize": "14px", "lineHeight": "1.6"}),
                    ], style={"display": "flex", "alignItems": "flex-start"}),
                ], style={
                    "padding": "16px 20px",
                    "marginBottom": "12px",
                    "background": f"linear-gradient(135deg, rgba(30,30,60,0.8), rgba(20,20,50,0.6))",
                    "borderRadius": "12px",
                    "borderLeft": f"3px solid {colors[i % len(colors)]}",
                })
            )
        return insight_cards
