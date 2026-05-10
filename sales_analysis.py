"""
Sales Data Analysis & Dashboard
Author: Harsh Goyal
GitHub: https://github.com/harshgoyyal
Description: End-to-end sales data analysis using Python, Pandas, and Matplotlib/Seaborn.
             Includes data cleaning, EDA, KPI calculation, and visual dashboard.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

# ── CONFIG ────────────────────────────────────────────────────────────────
OUTPUT_DIR = "outputs"
CHARTS_DIR = "charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(CHARTS_DIR, exist_ok=True)

# ── 1. GENERATE REALISTIC SAMPLE DATASET ─────────────────────────────────
np.random.seed(42)

categories    = ["Technology", "Furniture", "Office Supplies"]
sub_cats      = {
    "Technology":      ["Phones", "Laptops", "Accessories"],
    "Furniture":       ["Chairs", "Tables", "Bookcases"],
    "Office Supplies": ["Pens", "Paper", "Binders"],
}
regions       = ["North", "South", "East", "West"]
segments      = ["Consumer", "Corporate", "Home Office"]
n             = 1000

rows = []
for _ in range(n):
    cat    = np.random.choice(categories)
    subcat = np.random.choice(sub_cats[cat])
    sales  = round(np.random.uniform(50, 5000), 2)
    disc   = round(np.random.choice([0, 0.1, 0.2, 0.3, 0.5], p=[0.4,0.2,0.2,0.1,0.1]), 2)
    profit = round(sales * np.random.uniform(0.05, 0.35) * (1 - disc), 2)
    qty    = np.random.randint(1, 15)
    month  = np.random.randint(1, 13)
    year   = np.random.choice([2022, 2023, 2024])
    rows.append({
        "Order_Date":  pd.Timestamp(year=year, month=month, day=np.random.randint(1,28)),
        "Region":      np.random.choice(regions),
        "Segment":     np.random.choice(segments),
        "Category":    cat,
        "Sub_Category":subcat,
        "Sales":       sales,
        "Quantity":    qty,
        "Discount":    disc,
        "Profit":      profit,
    })

df = pd.DataFrame(rows)
df.to_csv("data/superstore_sales.csv", index=False)
print("✅ Dataset generated:", df.shape)

# ── 2. DATA CLEANING ──────────────────────────────────────────────────────
print("\n📋 DATA OVERVIEW")
print("-" * 40)
print(f"Shape        : {df.shape}")
print(f"Null values  : {df.isnull().sum().sum()}")
print(f"Duplicates   : {df.duplicated().sum()}")
print(f"Date range   : {df['Order_Date'].min().date()} → {df['Order_Date'].max().date()}")

df["Year"]  = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.strftime("%b")

# ── 3. KPI SUMMARY ────────────────────────────────────────────────────────
print("\n📊 KEY PERFORMANCE INDICATORS")
print("-" * 40)
total_sales  = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin       = (total_profit / total_sales) * 100
avg_order    = df["Sales"].mean()
total_orders = len(df)

print(f"Total Sales    : ₹{total_sales:,.2f}")
print(f"Total Profit   : ₹{total_profit:,.2f}")
print(f"Profit Margin  : {margin:.1f}%")
print(f"Avg Order Value: ₹{avg_order:,.2f}")
print(f"Total Orders   : {total_orders}")

# Save KPI summary
kpi = pd.DataFrame({
    "Metric": ["Total Sales", "Total Profit", "Profit Margin %", "Avg Order Value", "Total Orders"],
    "Value":  [f"₹{total_sales:,.2f}", f"₹{total_profit:,.2f}", f"{margin:.1f}%",
                f"₹{avg_order:,.2f}", total_orders]
})
kpi.to_csv(f"{OUTPUT_DIR}/kpi_summary.csv", index=False)

# ── 4. ANALYSIS ───────────────────────────────────────────────────────────
sales_by_cat    = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
profit_by_cat   = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
sales_by_region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
sales_by_seg    = df.groupby("Segment")["Sales"].sum()
monthly_sales   = df.groupby(["Year","Month"])["Sales"].sum().reset_index()
monthly_sales   = monthly_sales.sort_values(["Year","Month"])
monthly_sales["Period"] = monthly_sales["Year"].astype(str) + "-" + monthly_sales["Month"].astype(str).str.zfill(2)
top_subcat      = df.groupby("Sub_Category")["Sales"].sum().sort_values(ascending=False).head(7)

# ── 5. DASHBOARD VISUALIZATION ────────────────────────────────────────────
plt.style.use("seaborn-v0_8-whitegrid")
PALETTE = ["#2563eb","#1e40af","#3b82f6","#60a5fa","#93c5fd","#bfdbfe","#dbeafe"]

fig = plt.figure(figsize=(18, 14), facecolor="#f8fafc")
fig.suptitle("Sales Performance Dashboard", fontsize=22, fontweight="bold",
             color="#1a2b4a", y=0.98)

gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.35)

# --- KPI Cards (top row) ---
kpi_vals  = [f"₹{total_sales/1e3:.1f}K", f"₹{total_profit/1e3:.1f}K",
             f"{margin:.1f}%", f"₹{avg_order:.0f}"]
kpi_names = ["Total Sales", "Total Profit", "Profit Margin", "Avg Order"]
kpi_colors= ["#2563eb","#16a34a","#d97706","#7c3aed"]

for i, (val, name, col) in enumerate(zip(kpi_vals, kpi_names, kpi_colors)):
    ax = fig.add_subplot(gs[0, i if i < 3 else 2])
    ax.set_facecolor(col)
    ax.text(0.5, 0.62, val, ha="center", va="center", fontsize=20,
            fontweight="bold", color="white", transform=ax.transAxes)
    ax.text(0.5, 0.28, name, ha="center", va="center", fontsize=11,
            color="white", alpha=0.9, transform=ax.transAxes)
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values(): spine.set_visible(False)

# Add 4th KPI card
ax4 = fig.add_subplot(gs[0, 3 if gs.get_geometry()[1] > 3 else 2])

# --- Sales by Category (bar) ---
ax1 = fig.add_subplot(gs[1, 0])
bars = ax1.barh(sales_by_cat.index, sales_by_cat.values, color=PALETTE[:3], edgecolor="white")
ax1.set_title("Sales by Category", fontweight="bold", color="#1a2b4a")
ax1.set_xlabel("Sales (₹)")
for bar, val in zip(bars, sales_by_cat.values):
    ax1.text(bar.get_width()*1.01, bar.get_y()+bar.get_height()/2,
             f"₹{val/1e3:.1f}K", va="center", fontsize=8, color="#1a2b4a")

# --- Sales by Region (pie) ---
ax2 = fig.add_subplot(gs[1, 1])
wedges, texts, autotexts = ax2.pie(
    sales_by_region.values, labels=sales_by_region.index,
    autopct="%1.1f%%", colors=PALETTE[:4], startangle=140,
    pctdistance=0.75, wedgeprops=dict(edgecolor="white", linewidth=2)
)
for at in autotexts: at.set_fontsize(8); at.set_color("white"); at.set_fontweight("bold")
ax2.set_title("Sales by Region", fontweight="bold", color="#1a2b4a")

# --- Sales by Segment (donut) ---
ax3 = fig.add_subplot(gs[1, 2])
wedges2, _, autotexts2 = ax3.pie(
    sales_by_seg.values, labels=sales_by_seg.index,
    autopct="%1.1f%%", colors=["#2563eb","#7c3aed","#16a34a"],
    startangle=90, pctdistance=0.8,
    wedgeprops=dict(width=0.5, edgecolor="white", linewidth=2)
)
for at in autotexts2: at.set_fontsize(8); at.set_fontweight("bold"); at.set_color("white")
ax3.set_title("Sales by Segment", fontweight="bold", color="#1a2b4a")

# --- Monthly Sales Trend ---
ax5 = fig.add_subplot(gs[2, 0:2])
for yr, grp in monthly_sales.groupby("Year"):
    ax5.plot(grp["Month"], grp["Sales"], marker="o", linewidth=2.5,
             markersize=5, label=str(yr))
ax5.set_title("Monthly Sales Trend by Year", fontweight="bold", color="#1a2b4a")
ax5.set_xlabel("Month"); ax5.set_ylabel("Sales (₹)")
ax5.set_xticks(range(1,13))
ax5.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], fontsize=8)
ax5.legend(title="Year", fontsize=8)

# --- Top Sub-Categories ---
ax6 = fig.add_subplot(gs[2, 2])
colors_grad = sns.color_palette("Blues_d", len(top_subcat))[::-1]
bars2 = ax6.barh(top_subcat.index[::-1], top_subcat.values[::-1], color=colors_grad)
ax6.set_title("Top Sub-Categories", fontweight="bold", color="#1a2b4a")
ax6.set_xlabel("Sales (₹)")
for bar, val in zip(bars2, top_subcat.values[::-1]):
    ax6.text(bar.get_width()*1.01, bar.get_y()+bar.get_height()/2,
             f"₹{val/1e3:.1f}K", va="center", fontsize=7.5, color="#1a2b4a")

plt.savefig(f"{CHARTS_DIR}/sales_dashboard.png", dpi=150, bbox_inches="tight",
            facecolor="#f8fafc")
plt.close()
print(f"\n✅ Dashboard saved → {CHARTS_DIR}/sales_dashboard.png")

# ── 6. EXPORT SUMMARIES ───────────────────────────────────────────────────
df.groupby("Category").agg(
    Total_Sales=("Sales","sum"), Total_Profit=("Profit","sum"),
    Avg_Discount=("Discount","mean"), Orders=("Sales","count")
).round(2).to_csv(f"{OUTPUT_DIR}/category_summary.csv")

df.groupby("Region").agg(
    Total_Sales=("Sales","sum"), Total_Profit=("Profit","sum")
).round(2).to_csv(f"{OUTPUT_DIR}/region_summary.csv")

print(f"✅ Summary CSVs saved → {OUTPUT_DIR}/")
print("\n🎉 Analysis complete!")
