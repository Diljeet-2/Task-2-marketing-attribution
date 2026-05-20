"""
==============================================================================
Plotly Dash Dashboard — Layouts
==============================================================================
Defines the visual layout and component structure for the attribution
analytics dashboard.
==============================================================================
"""

import dash
from dash import html, dcc
import dash_bootstrap_components as dbc


def create_kpi_card(card_id: str, title: str, icon: str = "📊") -> dbc.Card:
    """Create a KPI metric card."""
    return dbc.Card(
        dbc.CardBody([
            html.Div([
                html.Span(icon, style={"fontSize": "24px", "marginRight": "8px"}),
                html.Span(title, style={
                    "fontSize": "13px", "fontWeight": "500",
                    "color": "rgba(255,255,255,0.7)", "textTransform": "uppercase",
                    "letterSpacing": "0.5px",
                }),
            ], style={"marginBottom": "8px"}),
            html.H3(id=card_id, style={
                "fontSize": "28px", "fontWeight": "700", "margin": "0",
                "color": "#FFFFFF",
            }),
        ]),
        style={
            "background": "linear-gradient(135deg, rgba(30,30,60,0.9), rgba(20,20,50,0.95))",
            "border": "1px solid rgba(255,255,255,0.08)",
            "borderRadius": "16px",
            "backdropFilter": "blur(20px)",
        },
    )


def create_layout() -> html.Div:
    """Build the full dashboard layout."""
    return html.Div([
        # ── Header ──
        html.Div([
            html.Div([
                html.H1("TEYZIX CORE", style={
                    "fontSize": "14px", "fontWeight": "700", "letterSpacing": "3px",
                    "color": "#818CF8", "margin": "0",
                }),
                html.H2("Multi-Touch Marketing Attribution Analysis", style={
                    "fontSize": "28px", "fontWeight": "800", "margin": "4px 0 0 0",
                    "background": "linear-gradient(90deg, #C084FC, #818CF8, #60A5FA)",
                    "WebkitBackgroundClip": "text", "WebkitTextFillColor": "transparent",
                }),
            ], style={"flex": "1"}),
            html.Div([
                html.Div(id="header-stats", style={
                    "textAlign": "right", "color": "rgba(255,255,255,0.6)", "fontSize": "13px",
                }),
            ]),
        ], style={
            "display": "flex", "alignItems": "center", "justifyContent": "space-between",
            "padding": "24px 32px",
            "background": "linear-gradient(135deg, rgba(15,15,35,0.98), rgba(20,10,40,0.98))",
            "borderBottom": "1px solid rgba(255,255,255,0.06)",
        }),

        # ── KPI Cards ──
        dbc.Row([
            dbc.Col(create_kpi_card("kpi-journeys", "Total Journeys", "🛤️"), width=2),
            dbc.Col(create_kpi_card("kpi-conversions", "Conversions", "🎯"), width=2),
            dbc.Col(create_kpi_card("kpi-conv-rate", "Conv. Rate", "📈"), width=2),
            dbc.Col(create_kpi_card("kpi-revenue", "Total Revenue", "💰"), width=2),
            dbc.Col(create_kpi_card("kpi-cost", "Total Cost", "💸"), width=2),
            dbc.Col(create_kpi_card("kpi-roi", "Overall ROI", "🚀"), width=2),
        ], className="g-3", style={"padding": "20px 24px 0 24px"}),

        # ── Filters ──
        dbc.Row([
            dbc.Col([
                html.Label("Attribution Model", style={
                    "color": "rgba(255,255,255,0.7)", "fontSize": "12px",
                    "fontWeight": "600", "textTransform": "uppercase", "letterSpacing": "0.5px",
                }),
                dcc.Dropdown(
                    id="model-selector",
                    options=[
                        {"label": "All Models", "value": "All"},
                        {"label": "First-Touch", "value": "First-Touch"},
                        {"label": "Last-Touch", "value": "Last-Touch"},
                        {"label": "Linear", "value": "Linear"},
                        {"label": "Time-Decay", "value": "Time-Decay"},
                        {"label": "Markov Chain", "value": "Markov Chain"},
                    ],
                    value="All",
                    clearable=False,
                    style={"backgroundColor": "#1E1E3E", "color": "#FFF", "borderRadius": "10px"},
                ),
            ], width=3),
            dbc.Col([
                html.Label("Channel Filter", style={
                    "color": "rgba(255,255,255,0.7)", "fontSize": "12px",
                    "fontWeight": "600", "textTransform": "uppercase", "letterSpacing": "0.5px",
                }),
                dcc.Dropdown(
                    id="channel-filter",
                    multi=True,
                    placeholder="All Channels",
                    style={"backgroundColor": "#1E1E3E", "color": "#FFF", "borderRadius": "10px"},
                ),
            ], width=5),
            dbc.Col([
                html.Label("Metric", style={
                    "color": "rgba(255,255,255,0.7)", "fontSize": "12px",
                    "fontWeight": "600", "textTransform": "uppercase", "letterSpacing": "0.5px",
                }),
                dcc.RadioItems(
                    id="metric-selector",
                    options=[
                        {"label": " Conversions", "value": "attributed_conversions"},
                        {"label": " Revenue ($)", "value": "attributed_revenue"},
                    ],
                    value="attributed_conversions",
                    inline=True,
                    style={"color": "rgba(255,255,255,0.8)", "marginTop": "8px"},
                    inputStyle={"marginRight": "4px"},
                    labelStyle={"marginRight": "16px"},
                ),
            ], width=4),
        ], style={
            "padding": "16px 24px",
            "margin": "16px 24px",
            "background": "rgba(30,30,60,0.6)",
            "borderRadius": "16px",
            "border": "1px solid rgba(255,255,255,0.06)",
        }),

        # ── Row 1: Attribution Comparison + Channel Breakdown ──
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Attribution Model Comparison", style={
                            "color": "#C084FC", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Channel credit across models", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-model-comparison", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=7),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Channel Distribution", style={
                            "color": "#818CF8", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Share of attributed credit", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-channel-pie", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=5),
        ], className="g-3", style={"padding": "0 24px"}),

        # ── Row 2: ROI Heatmap + Journey Funnel ──
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("ROI by Channel & Model", style={
                            "color": "#60A5FA", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Return on investment heatmap", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-roi-heatmap", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Touchpoint Distribution", style={
                            "color": "#34D399", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Journey length vs conversion", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-touchpoint-dist", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=6),
        ], className="g-3", style={"padding": "16px 24px 0 24px"}),

        # ── Row 3: Budget Recommendation + Channel Rankings ──
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Budget Optimization", style={
                            "color": "#FBBF24", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Current vs recommended allocation", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-budget", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Channel Rank Stability", style={
                            "color": "#F472B6", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Ranking consistency across models", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-rank-stability", config={"displayModeBar": False}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=6),
        ], className="g-3", style={"padding": "16px 24px 0 24px"}),

        # ── Row 4: Sankey Diagram ──
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("Customer Journey Flow", style={
                            "color": "#A78BFA", "fontWeight": "700", "marginBottom": "4px",
                        }),
                        html.P("Top converting channel sequences (Sankey)", style={
                            "color": "rgba(255,255,255,0.4)", "fontSize": "12px", "margin": "0",
                        }),
                        dcc.Graph(id="chart-sankey", config={"displayModeBar": False},
                                  style={"height": "450px"}),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=12),
        ], className="g-3", style={"padding": "16px 24px 0 24px"}),

        # ── Row 5: Insights & Recommendations ──
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("💡 Key Insights & Recommendations", style={
                            "color": "#FBBF24", "fontWeight": "700", "marginBottom": "16px",
                        }),
                        html.Div(id="insights-container"),
                    ]),
                ], style={
                    "background": "rgba(20,20,45,0.9)", "border": "1px solid rgba(255,255,255,0.06)",
                    "borderRadius": "16px",
                }),
            ], width=12),
        ], className="g-3", style={"padding": "16px 24px 24px 24px"}),

        # ── Footer ──
        html.Div([
            html.P("TEYZIX CORE — Multi-Touch Marketing Attribution System  |  Powered by Plotly Dash", style={
                "textAlign": "center", "color": "rgba(255,255,255,0.3)", "fontSize": "12px",
                "padding": "16px", "margin": "0",
            }),
        ]),

    ], style={
        "minHeight": "100vh",
        "background": "linear-gradient(180deg, #0A0A1A 0%, #0F0F2D 50%, #0A0A1A 100%)",
        "fontFamily": "'Inter', 'Segoe UI', sans-serif",
    })
