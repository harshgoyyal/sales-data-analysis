# 📊 Sales Data Analysis & Dashboard

> End-to-end sales data analysis using Python, Pandas, and Matplotlib/Seaborn — featuring KPI tracking, regional insights, and a multi-panel visual dashboard.

---

## 🧠 Project Overview

This project performs a complete sales performance analysis on a retail superstore dataset. It covers data generation/cleaning, exploratory data analysis (EDA), KPI calculation, and a comprehensive visual dashboard — skills directly applicable to Business Intelligence and Data Science roles.

---

## 📁 Project Structure

```
project1_sales_analysis/
│
├── data/
│   └── superstore_sales.csv       # Auto-generated dataset
│
├── outputs/
│   ├── kpi_summary.csv            # Key performance indicators
│   ├── category_summary.csv       # Sales & profit by category
│   └── region_summary.csv         # Sales & profit by region
│
├── charts/
│   └── sales_dashboard.png        # Multi-panel visual dashboard
│
├── sales_analysis.py              # Main analysis script
├── requirements.txt               # Dependencies
└── README.md
```

---

## 📌 Key Features

- **Data Generation** — Realistic 1,000-row retail sales dataset with categories, regions, segments
- **Data Cleaning** — Null checks, duplicate detection, date parsing
- **KPI Dashboard** — Total Sales, Profit, Margin %, Avg Order Value
- **Visual Dashboard** (6 charts):
  - KPI Cards
  - Sales by Category (horizontal bar)
  - Sales by Region (pie chart)
  - Sales by Segment (donut chart)
  - Monthly Sales Trend by Year (line chart)
  - Top Sub-Categories (bar chart)
- **CSV Exports** — Automated summary reports

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Pandas | Data manipulation & EDA |
| NumPy | Numerical operations |
| Matplotlib | Custom visualizations |
| Seaborn | Statistical plotting |

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/harshgoyyal/sales-data-analysis.git
cd sales-data-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the analysis
python sales_analysis.py
```

---

## 📊 Sample Insights

- **Technology** generates the highest revenue among all categories
- **North & West** regions outperform other regions in total sales
- Sales show a clear **upward trend** towards Q4 each year
- **Laptops and Phones** are the top-performing sub-categories

---

## 👤 Author

**Harsh Goyal**
- 📧 harshgoyyal@gmail.com
- 🔗 [LinkedIn](https://www.linkedin.com/in/harsh-goyal-927496234)
- 💻 [GitHub](https://github.com/harshgoyyal)
