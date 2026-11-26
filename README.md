# 🌐 Real-World Data Analysis & Exploration

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458.svg?logo=pandas)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.0%2B-013243.svg?logo=numpy)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8%2B-11557c.svg)](https://matplotlib.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An end-to-end data exploration, data cleaning, and business intelligence pipeline analyzing a multi-dimensional real-world E-Commerce and Retail Customer Transactions dataset. Built using **Pandas** for ingestion, cleaning, filtering, sorting, grouping, and aggregations, **NumPy** for statistical computing and correlation modeling, and **Matplotlib** for publication-ready visual storytelling.

Compatible with **VS Code**, **Terminal CLI**, and **Google Colab**.

---

## 📌 Project Objectives & Workflow

1. **Import & Ingestion:** Load multi-feature transactional records spanning customer demographics, product hierarchies, pricing, discounts, shipping, and ratings.
2. **Handle Duplicates & Missing Values:** Audit raw data quality, detect and eliminate duplicate transactions, and apply mode and median imputation.
3. **Filtering & Slicing:** Query specific cohorts such as high-value orders ($Sales > \$1,000$), unprofitable orders ($Profit < \$0$), and satisfied fast-delivery buyers.
4. **Sorting & Ranking:** Rank transactions by sales revenue, net profit, and profit margins.
5. **Grouping & Aggregations:** Calculate multi-metric aggregated KPIs by Product Category, Geographic Region, Customer Segment, and Monthly Time Series.
6. **Variable Relationships:** Compute Pearson correlation matrices across financial and operational drivers (Discount vs Margin, Delivery Days vs Rating).
7. **Visual Storytelling:** Generate high-resolution Matplotlib charts, including category comparisons, regression elasticity curves, time-series trends, and a 4-panel executive dashboard.

---

## 📂 Project Structure

```text
real-world-data-analysis/
│
├── data/
│   ├── ecommerce_customer_transactions.csv   # Raw transactions (with duplicates & missing values)
│   └── cleaned_ecommerce_transactions.csv   # Deduplicated and imputed dataset
│
├── notebooks/
│   └── real_world_data_analysis.ipynb       # Interactive Colab / VS Code notebook
│
├── outputs/
│   ├── data_analysis_summary.md             # Written analytical summary report
│   └── plots/                               # High-resolution Matplotlib visual assets
│       ├── executive_dashboard.png          # 4-quadrant executive business dashboard
│       ├── sales_profit_by_category.png     # Grouped bar chart comparing sales and profit
│       ├── discount_vs_profit_margin.png    # Scatter plot with regression elasticity trendline
│       ├── monthly_sales_trend.png          # Time-series line chart tracking revenue and profit
│       └── delivery_time_vs_rating.png      # Delivery duration vs customer rating
│
├── src/
│   ├── __init__.py
│   ├── data_processor.py                    # Data ingestion, cleaning, grouping, and aggregations
│   └── visualizer.py                        # Matplotlib chart rendering engine
│
├── generate_dataset.py                      # Data generation script
├── main.py                                  # CLI pipeline orchestrator
├── requirements.txt                         # Project dependencies
├── .gitignore
└── README.md                                # Project documentation & submission guide
```

---

## 📊 Key Analytical Insights

From analyzing 810 validated transactions across 5 geographic regions and 3 major categories:

- **Total Revenue:** **$1,112,122.30** across all channels.
- **Total Net Profit:** **$161,846.56** representing an overall net margin of **14.55%**.
- **Profitable Order Share:** **88.27%** of transactions operated at a positive net margin.
- **Discount Rate Elasticity ($r = -0.815$):** Severe negative correlation between discount rates and profit margin. Transaction margins invert into negative territory once discounts exceed **20%**.
- **Delivery Time vs. Rating ($r = -0.219$):** Deliveries completed within 1–3 days average **4.4★**, while orders delayed beyond 7 days drop to **3.1★**.
- **Category Powerhouse:** Technology drove the highest volume (**$597,429.51** in sales and **$111,080.08** in profit, 19.3% margin), outperforming Furniture (8.97% margin) and Office Supplies (11.55% margin).

---

## 📈 Visualizations Showcase

| Visualization | Description |
| :--- | :--- |
| **Executive Dashboard** | `outputs/plots/executive_dashboard.png` — 4-quadrant executive summary combining category sales, customer segment share, discount elasticity, and regional sales. |
| **Category Comparison** | `outputs/plots/sales_profit_by_category.png` — Dual-bar chart comparing gross sales against net profit across product lines. |
| **Discount vs Margin** | `outputs/plots/discount_vs_profit_margin.png` — Scatter plot with linear regression trendline quantifying margin degradation. |
| **Monthly Trends** | `outputs/plots/monthly_sales_trend.png` — Dual-axis time series tracking seasonal sales and profitability trajectories. |
| **Delivery vs Rating** | `outputs/plots/delivery_time_vs_rating.png` — Bar chart highlighting the critical impact of fulfillment speed on customer satisfaction. |

---

## 🚀 Installation & Usage

### 1. Clone the Repository
```bash
git clone https://github.com/moryesoham4-SR/Real-World-E-Commerce-Data-Analysis-Exploration-application.git
cd Real-World-E-Commerce-Data-Analysis-Exploration-application
```

### 2. Set Up a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Full Analytics Pipeline
```bash
python main.py
```

### 5. Run the Interactive Colab / Jupyter Notebook
```bash
jupyter notebook notebooks/real_world_data_analysis.ipynb
```
Or upload `notebooks/real_world_data_analysis.ipynb` and `data/ecommerce_customer_transactions.csv` to **Google Colab** to execute interactively.

---

## 📢 LinkedIn Post Draft for Dashboard Submission

```markdown
🚀 Excited to share my latest Data Analysis project: Real-World E-Commerce Analytics & Exploration built with Python, Pandas, NumPy, and Matplotlib!

📌 Project Highlights:
• Ingested, audited, and cleaned an 800+ record multi-dimensional real-world E-Commerce dataset.
• Handled duplicates and missing values systematically using Mode and robust NumPy Median imputation.
• Applied advanced Pandas operations: multi-condition filtering, sorting, and hierarchical grouping/aggregations across Product Categories, Geographic Regions, and Customer Segments.
• Analyzed key variable relationships: quantified the inverse correlation between Discount Rate and Profit Margin (r = -0.82) and identified delivery speed thresholds directly influencing Customer Ratings.
• Built publication-grade Matplotlib visualizations: category sales vs profit, regression elasticity curves, monthly trends, and an executive 4-panel dashboard.

🔗 GitHub Repository: https://github.com/moryesoham4-SR/Real-World-E-Commerce-Data-Analysis-Exploration-application

#Python #Pandas #NumPy #Matplotlib #DataScience #DataAnalytics #EDA #BusinessIntelligence #OpenSource
```
