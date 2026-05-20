# TEYZIX CORE — Multi-Touch Marketing Attribution Analysis

> Advanced marketing attribution analytics system that evaluates the contribution of different marketing channels in lead generation journeys using multiple attribution models.

---

## 🎯 Overview

This system analyzes customer journeys across **7 marketing channels** using **5 attribution models** to provide actionable insights for budget optimization and marketing ROI improvement.

### Attribution Models Implemented
| Model | Description |
|-------|-------------|
| **First-Touch** | 100% credit to the first touchpoint in the converting journey |
| **Last-Touch** | 100% credit to the last touchpoint before conversion |
| **Linear** | Equal credit distributed among all touchpoints |
| **Time-Decay** | Exponentially increasing credit toward conversion (7-day half-life) |
| **Markov Chain** | Data-driven probability model using removal effects to determine true channel contribution |

### Marketing Channels Analyzed
- Organic Search, Paid Search, Social Media, Email Marketing, Display Ads, Referral, Direct

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Pandas** — Data manipulation & pipeline
- **Plotly Dash** — Interactive dashboard
- **Dash Bootstrap Components** — UI framework
- **NumPy / SciPy** — Numerical computation

---

## 📂 Project Structure

```
task 2/
├── data/
│   ├── generate_dataset.py          # Synthetic dataset generator
│   └── marketing_touchpoints.csv    # Generated dataset
├── src/
│   ├── __init__.py
│   ├── preprocessing.py             # Data ingestion & cleaning
│   ├── attribution_models.py        # 5 attribution models (including Markov Chain)
│   ├── analysis.py                  # ROI, budget, insights
│   └── utils.py                     # Helpers & constants
├── dashboard/
│   ├── __init__.py
│   ├── app.py                       # Main Dash application
│   ├── layouts.py                   # Dashboard layouts
│   └── callbacks.py                 # Interactive callbacks
├── reports/
│   └── marketing_insights_report.md # Final insights report
├── requirements.txt
├── README.md
└── main.py                          # Entry point
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python main.py
```

This will:
1. Generate the synthetic dataset (if not present)
2. Run the preprocessing pipeline
3. Execute all 5 attribution models
4. Launch the interactive dashboard at **http://127.0.0.1:8050**

### 3. Open Dashboard
Navigate to `http://127.0.0.1:8050` in your browser.

---

## 📊 Dashboard Features

- **KPI Cards** — Journeys, conversions, revenue, ROI at a glance
- **Model Comparison** - Side-by-side channel attribution across all 5 models
- **Channel Distribution** — Pie/donut chart of attribution share
- **ROI Heatmap** — Channel × Model ROI matrix
- **Touchpoint Distribution** — Journey length vs conversion analysis
- **Budget Optimization** — Current vs recommended budget allocation
- **Channel Rank Stability** — How consistently channels rank across models
- **Customer Journey Flow** — Sankey diagram of top converting paths
- **Insights & Recommendations** — Data-driven actionable recommendations

---

## 📝 Dataset Note

The dataset used in this analysis is **synthetically generated** (clearly labeled in `data/generate_dataset.py`). It simulates realistic multi-touch marketing journeys with:
- 3,000 unique users
- ~4,500 customer journeys
- ~18,000 touchpoints
- 7 marketing channels
- 17 campaign types

---

## 📄 License

This project was developed for the TEYZIX CORE Data Analytics Task DA-2.
