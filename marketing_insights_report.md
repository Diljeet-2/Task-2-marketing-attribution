# TEYZIX CORE - Marketing Attribution Insights Report

## Multi-Touch Marketing Attribution Analysis
**Report Date:** May 2026  
**Analysis Period:** January 2025 - December 2025  
**Prepared for:** TEYZIX CORE Marketing Division

---

## 1. Executive Summary

This report presents the findings from a comprehensive multi-touch marketing attribution analysis conducted across TEYZIX CORE's lead generation channels. Four attribution models were applied to **4,772 customer journeys** comprising **19,682 touchpoints** across 7 marketing channels.

### Key Findings at a Glance

| Metric | Value |
|--------|-------|
| Total Journeys Analyzed | 4,772 |
| Converted Journeys | 1,680 |
| Overall Conversion Rate | 35.2% |
| Total Revenue | $459,643 |
| Total Marketing Cost | $22,391 |
| Overall ROI | 1,952.8% |
| Avg. Touchpoints to Convert | 4.7 |
| Avg. Journey Duration | 18.5 days |
| Avg. Conversion Value | $273.60 |

---

## 2. Channel Performance Overview

### 2.1 Channel Attribution by Model (Conversions)

| Channel | First-Touch | Last-Touch | Linear | Time-Decay | Markov Chain |
|---------|-------------|------------|--------|------------|--------------|
| Organic Search | 358 | 379 | 364.2 | 374.9 | 327.1 |
| Social Media | 331 | 318 | 332.4 | 328.5 | 301.4 |
| Paid Search | 312 | 316 | 305.7 | 305.9 | 289.8 |
| Email Marketing | 211 | 190 | 205.2 | 200.8 | 219.0 |
| Display Ads | 164 | 176 | 166.4 | 168.4 | 192.7 |
| Referral | 175 | 182 | 173.5 | 174.3 | 191.3 |
| Direct | 129 | 119 | 132.5 | 127.1 | 158.6 |

### 2.2 Channel ROI Analysis (Time-Decay Model)

| Channel | Attributed Revenue | Total Cost | ROI (%) | Cost/Conversion |
|---------|-------------------|------------|---------|-----------------|
| Direct | $34,501 | $160 | 21,487% | $1.26 |
| Email Marketing | $55,197 | $726 | 7,503% | $3.62 |
| Organic Search | $102,422 | $2,130 | 4,710% | $5.68 |
| Display Ads | $44,263 | $1,781 | 2,385% | $10.57 |
| Social Media | $91,961 | $4,700 | 1,857% | $14.30 |
| Referral | $48,668 | $2,887 | 1,586% | $16.56 |
| Paid Search | $82,630 | $10,008 | 726% | $32.71 |

---

## 3. Attribution Model Comparison

### 3.1 Model Descriptions

- **First-Touch Attribution**: Assigns 100% credit to the first channel a user interacted with. Best for measuring awareness-stage channels.
- **Last-Touch Attribution**: Assigns 100% credit to the final channel before conversion. Best for measuring closing-stage channels.
- **Linear Attribution**: Distributes credit equally across all touchpoints. Provides a balanced view of the entire journey.
- **Time-Decay Attribution**: Assigns exponentially increasing credit to touchpoints closer to conversion (7-day half-life). Best for capturing recency effects.
- **Markov Chain Attribution**: Data-driven probabilistic model that calculates the true contribution of each channel by measuring the "removal effect"—how much conversion probabilities drop when a specific channel is removed from the customer journey.

### 3.2 Model Agreement Analysis

All four models show **perfect rank agreement** across channels. This indicates that channel performance is consistent regardless of position in the journey:

| Channel | Rank (All Models) |
|---------|:-----------------:|
| Organic Search | 1 |
| Social Media | 2 |
| Paid Search | 3 |
| Email Marketing | 4 |
| Referral | 5 |
| Display Ads | 6 |
| Direct | 7 |

**Interpretation**: The high model agreement suggests that TEYZIX CORE's top-performing channels (Organic Search, Social Media, Paid Search) are effective across all stages of the customer journey - from awareness to conversion.

### 3.3 Notable Differences Between Models

While rankings are consistent, the **magnitude** of attribution varies:
- **Organic Search** gains more credit under Last-Touch (+21 conversions vs. First-Touch), suggesting it is stronger as a closing channel.
- **Social Media** gains more credit under First-Touch (+13 conversions vs. Last-Touch), confirming its role as an awareness driver.
- **Email Marketing** scores higher under First-Touch (+21 vs. Last-Touch), indicating its effectiveness in initiating customer journeys.

---

## 4. Customer Journey Analysis

### 4.1 Journey Length Insights

| Segment | Avg. Touchpoints |
|---------|:----------------:|
| Converting Journeys | 4.68 |
| Non-Converting Journeys | 3.82 |
| Difference | +0.86 |

Converting journeys have **22.5% more touchpoints** than non-converting ones, confirming that multi-touch engagement significantly increases conversion probability.

### 4.2 Top Converting Channel Sequences

| Journey Path | Conversions | Avg. Value |
|-------------|:-----------:|:----------:|
| Organic Search (single) | 10 | $240.55 |
| Paid Search (single) | 9 | $264.48 |
| Social Media -> Paid Search | 9 | $362.96 |
| Referral (single) | 7 | $351.42 |
| Social Media (single) | 7 | $313.32 |
| Organic Search -> Organic Search | 6 | $199.80 |
| Paid Search -> Social Media | 6 | $361.31 |

**Key Insight**: Multi-channel journeys (e.g., Social Media -> Paid Search at $363 avg.) generate **higher conversion values** than single-channel journeys, reinforcing the value of cross-channel marketing strategies.

---

## 5. Budget Optimization Recommendations

Based on the Time-Decay attribution model (which best captures the recency effect in marketing), the following budget reallocation is recommended:

### 5.1 Recommended Budget Allocation

| Channel | Current Budget | Recommended | Change (%) |
|---------|:-------------:|:-----------:|:----------:|
| Direct | $160 | $7,849 | +4,811% |
| Email Marketing | $726 | $3,575 | +392% |
| Organic Search | $2,130 | $3,570 | +68% |
| Display Ads | $1,781 | $1,694 | -5% |
| Social Media | $4,700 | $2,371 | -49% |
| Referral | $2,887 | $1,458 | -50% |
| Paid Search | $10,008 | $1,873 | -81% |

### 5.2 Rationale

1. **Direct Channel (+4,811%)**: Despite low volume, Direct has an extraordinary ROI of 21,487% with only $1.26 cost per conversion. Increasing investment in brand awareness that drives direct visits would yield significant returns.

2. **Email Marketing (+392%)**: At $3.62 per conversion and 7,503% ROI, email marketing is severely underfunded. Expanding email campaigns, especially nurture sequences and onboarding drips, should be a top priority.

3. **Organic Search (+68%)**: As the #1 channel by conversion volume with 4,710% ROI, additional SEO investment is well-justified.

4. **Paid Search (-81%)**: While delivering the most revenue in absolute terms, Paid Search has the highest cost per conversion ($32.71) and lowest ROI (726%). Budget should be optimized by focusing on high-performing campaigns (PPC_Brand, PPC_Retarget) and reducing generic keyword spending.

---

## 6. Actionable Recommendations

### Immediate Actions (0-30 days)

1. **Reallocate 40% of Paid Search budget** to Email Marketing and Organic Search channels, which show 10x and 6x better ROI respectively.

2. **Launch email nurture campaigns** targeting the 3,092 non-converting journeys. With 35.2% of journeys already converting, even a modest improvement could yield substantial revenue gains.

3. **Optimize for 4-5 touchpoint journeys**: Since converting users average 4.7 touchpoints, design multi-step campaigns that guide users through this optimal journey length.

### Medium-Term Actions (30-90 days)

4. **Invest in cross-channel sequences**: The Social Media -> Paid Search path generates $363 average conversion value (33% above average). Create automated cross-channel campaigns that replicate successful paths.

5. **Strengthen Direct channel**: Invest in brand-building activities that drive direct visits, given the channel's extraordinary ROI.

6. **Implement retargeting**: Focus on Display Ads retargeting for users who have 3+ touchpoints but haven't converted. The data shows that additional touchpoints significantly increase conversion probability.

### Strategic Actions (90+ days)

7. **Deploy real-time attribution**: Move from batch analysis to real-time attribution tracking to enable dynamic budget allocation.

8. **Test incremental attribution**: Implement controlled experiments to measure the true incremental impact of each channel beyond correlation-based attribution.

---

## 7. Methodology Notes

- **Dataset**: Synthetically generated data simulating realistic multi-touch marketing journeys (clearly labeled as synthetic)
- **Time-Decay Half-Life**: 7 days (168 hours) - touchpoints within 7 days of conversion receive > 50% of credit
- **Budget Optimization**: Uses a blended score of 60% ROI weight + 40% conversion volume weight
- **Tools**: Python 3.10+, Pandas, Plotly Dash

---

## 8. Appendix

### A. Channel Definitions

| Channel | Description |
|---------|-------------|
| Organic Search | Non-paid search engine traffic (SEO) |
| Paid Search | Pay-per-click search advertising (PPC) |
| Social Media | Facebook, Instagram, LinkedIn, Twitter campaigns |
| Email Marketing | Newsletters, drip campaigns, promotional emails |
| Display Ads | Banner ads, native content, retargeting |
| Referral | Partner programs, affiliate networks |
| Direct | Direct website visits (typed URL, bookmarks) |

### B. Attribution Model Selection Guide

| Use Case | Recommended Model |
|----------|:----------------:|
| Measuring brand awareness | First-Touch |
| Optimizing conversion funnels | Last-Touch |
| Balanced budget planning | Linear |
| Recency-weighted optimization | Time-Decay |

---

*Report generated by TEYZIX CORE Attribution Analytics Engine*  
*Task ID: DA-2 | Domain: Data Analytics | Difficulty: Advanced*
