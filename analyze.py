"""Week 03 - Executive Report for a Campus Store (synthetic data)."""
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# ---- 1. Synthetic dataset: 60 orders over 8 days, 3 categories, 2 regions ----
catalog = {  # category: [(product, unit price)]
    "Stationery": [("Notebook", 4.50), ("Pen Pack", 3.25), ("Highlighters", 5.75)],
    "Apparel":    [("Hoodie", 38.00), ("T-Shirt", 17.50), ("Cap", 14.00)],
    "Electronics":[("USB-C Cable", 12.99), ("Earbuds", 29.99), ("Power Bank", 34.50)],
}
regions = ["North Campus", "South Campus"]
dates = pd.date_range("2026-11-02", periods=8, freq="D")
rows = []
for i in range(1, 61):
    cat = rng.choice(list(catalog), p=[0.4, 0.3, 0.3])
    prod, price = catalog[cat][rng.integers(0, 3)]
    rows.append({"order_id": f"ORD{i:04d}",
                 "date": dates[rng.integers(0, len(dates))].date(),
                 "region": rng.choice(regions, p=[0.55, 0.45]),
                 "category": cat, "product": prod,
                 "quantity": int(rng.integers(1, 6)), "unit_price": price})
df = pd.DataFrame(rows).sort_values(["date", "order_id"]).reset_index(drop=True)
df["revenue"] = (df.quantity * df.unit_price).round(2)
df.to_csv("data/campus_store_sales.csv", index=False)

# ---- 2. Aggregations ----
cat_rev = df.groupby("category").revenue.sum().sort_values(ascending=False)
daily = df.groupby("date").revenue.sum()
reg_rev = df.groupby("region").revenue.agg(["sum", "mean", "median", "count"]).round(2)

# ---- 3. Charts ----
def save(name):
    plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=150); plt.close()

plt.figure(figsize=(6, 4)); cat_rev.plot.bar(color=["#4C72B0", "#55A868", "#C44E52"])
plt.title("Revenue by Category"); plt.ylabel("Revenue ($)"); plt.xticks(rotation=0)
save("category_revenue")

plt.figure(figsize=(7, 4)); plt.plot(daily.index.astype(str), daily.values, marker="o")
plt.title("Daily Revenue"); plt.ylabel("Revenue ($)"); plt.xticks(rotation=45); plt.grid(alpha=.3)
save("daily_revenue")

plt.figure(figsize=(6, 4)); plt.hist(df.revenue, bins=10, color="#8172B2", edgecolor="white")
plt.title("Distribution of Order Revenue"); plt.xlabel("Order revenue ($)"); plt.ylabel("Orders")
save("order_revenue_distribution")

plt.figure(figsize=(6, 4))
plt.boxplot([df[df.region == r].revenue for r in regions], tick_labels=regions)
plt.title("Order Revenue by Region"); plt.ylabel("Order revenue ($)")
save("regional_comparison")

# ---- 4. Markdown report ----
best_day, worst_day = daily.idxmax(), daily.idxmin()
top_cat = cat_rev.index[0]
r = reg_rev
report = f"""# Executive Report: Campus Store Sales

**Period:** {dates[0].date()} to {dates[-1].date()} | **Orders:** {len(df)} | **Total revenue:** ${df.revenue.sum():,.2f} | **Avg order:** ${df.revenue.mean():,.2f}

*Data is synthetic (seed 42) - see `data/campus_store_sales.csv`.*

## Key Findings
- **{top_cat}** is the top category at ${cat_rev.iloc[0]:,.2f} ({cat_rev.iloc[0]/df.revenue.sum():.0%} of revenue).
- Best day was **{best_day}** (${daily.max():,.2f}); weakest was **{worst_day}** (${daily.min():,.2f}).
- **{r['sum'].idxmax()}** leads on total revenue; average order value is ${r.loc['North Campus','mean']:.2f} (North) vs ${r.loc['South Campus','mean']:.2f} (South).

## 1. Revenue by Category
![Category revenue](charts/category_revenue.png)

{chr(10).join(f"- {c}: ${v:,.2f}" for c, v in cat_rev.items())}

## 2. Daily Revenue
![Daily revenue](charts/daily_revenue.png)

Revenue fluctuates day to day; a few large orders drive the peaks.

## 3. Order Revenue Distribution
![Distribution](charts/order_revenue_distribution.png)

Most orders are small (median ${df.revenue.median():.2f}); a long right tail comes from multi-unit apparel and electronics purchases.

## 4. Regional Comparison
![Regional comparison](charts/regional_comparison.png)

{r.to_markdown()}

## Recommendations
1. Prioritise stock and promotions for **{top_cat}**.
2. Schedule staffing around the strongest days.
3. Bundle low-priced stationery with high-value items to lift average order value in the lower-performing region.

## Limitations
Synthetic data over only 8 days; patterns reflect the random generator, not real behaviour.
"""
open("report.md", "w").write(report)
print(report[:600])
