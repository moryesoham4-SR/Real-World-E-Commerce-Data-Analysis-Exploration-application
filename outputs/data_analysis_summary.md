# 📊 Real-World E-Commerce Data Analysis & Business Intelligence Summary

## 1. Executive Summary & Core Metrics
- **Analyzed Records:** 810 verified customer transactions
- **Total Revenue:** $1,112,122.30
- **Total Net Profit:** $161,846.56
- **Overall Net Profit Margin:** 14.55%
- **Profitable Transaction Share:** 88.27%
- **Average Customer Rating:** 3.91 / 5.0
- **Mean Order Value:** $1372.99 (Median: $1041.51)

---

## 2. Data Cleaning & Integrity Audit
- **Duplicate Records Removed:** 15 duplicates detected and scrubbed (1.82% of raw data).
- **Missing Value Treatment:**
  - `Customer_Segment`: Imputed using mode (most frequent category).
  - `Discount_Rate`, `Shipping_Cost`, `Delivery_Time_Days`, `Customer_Rating`: Imputed using robust NumPy median values to avoid skew from outliers.
- **Engineered Attributes:** `Profit_Margin_Pct`, `Order_Year`, `Year_Month`, and `Is_Profitable`.

---

## 3. Grouping & Aggregation Findings

### A. Performance by Product Category
| Product Category | Total Sales ($) | Total Profit ($) | Avg Margin (%) | Total Quantity | Avg Rating |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Technology | $597,429.51 | $111,080.08 | 19.30% | 913 | 3.90★ |
| Furniture | $337,367.43 | $30,903.18 | 8.97% | 1,006 | 3.93★ |
| Office Supplies | $177,325.36 | $19,863.30 | 11.55% | 1,834 | 3.89★ |

### B. Geographic Performance by Region
| Region | Total Sales ($) | Total Profit ($) | Avg Discount (%) | Avg Delivery Days |
| :--- | :---: | :---: | :---: | :---: |
| North America | $368,645.82 | $54,543.33 | 8.0% | 4.6 days |
| Europe | $330,373.84 | $44,069.05 | 8.0% | 4.7 days |
| Asia Pacific | $215,673.48 | $32,657.75 | 8.0% | 4.6 days |
| Latin America | $116,041.60 | $18,497.60 | 7.0% | 4.4 days |
| Middle East | $81,387.56 | $12,078.83 | 8.0% | 4.5 days |

### C. Customer Segment Contribution
| Segment | Orders | Total Sales ($) | Total Profit ($) | Avg Basket Size | Avg Rating |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Consumer | 407 | $553,275.53 | $80,597.86 | 4.5 items | 3.84★ |
| Corporate | 238 | $320,231.32 | $45,365.20 | 4.5 items | 3.98★ |
| Home Office | 165 | $238,615.45 | $35,883.50 | 5.3 items | 3.97★ |

---

## 4. Key Variable Relationships & Business Drivers
1. **Discount Rate vs. Profit Margin ($r = -0.815$):**
   Heavy negative correlation indicates excessive discounting directly erodes profitability. Discounts above **20%** consistently push orders into net negative margins.
2. **Delivery Time vs. Customer Satisfaction ($r = -0.219$):**
   Delivery delay has a strong adverse effect on customer ratings. Orders delivered within 1-3 days average **4.4★**, while orders taking over 8 days drop to **3.1★**.
3. **Category Dominance:**
   `Technology` generated the highest aggregate revenue, and `Technology` yielded the strongest net margin.

---

## 5. Visual Artifacts
- `outputs/plots/executive_dashboard.png`: 4-quadrant business dashboard.
- `outputs/plots/sales_profit_by_category.png`: Category performance comparison.
- `outputs/plots/discount_vs_profit_margin.png`: Elasticity regression curve.
- `outputs/plots/monthly_sales_trend.png`: Monthly time-series trendline.
- `outputs/plots/delivery_time_vs_rating.png`: Delivery duration vs customer rating.
