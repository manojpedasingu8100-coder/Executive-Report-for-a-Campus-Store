# Executive Report: Campus Store Sales

**Period:** 2026-11-02 to 2026-11-09 | **Orders:** 60 | **Total revenue:** $2,562.46 | **Avg order:** $42.71

*Data is synthetic (seed 42) - see `data/campus_store_sales.csv`.*

## Key Findings
- **Apparel** is the top category at $1,219.00 (48% of revenue).
- Best day was **2026-11-06** ($540.00); weakest was **2026-11-02** ($29.50).
- **South Campus** leads on total revenue; average order value is $34.88 (North) vs $52.27 (South).

## 1. Revenue by Category
![Category revenue](charts/category_revenue.png)

- Apparel: $1,219.00
- Electronics: $1,011.71
- Stationery: $331.75

## 2. Daily Revenue
![Daily revenue](charts/daily_revenue.png)

Revenue fluctuates day to day; a few large orders drive the peaks.

## 3. Order Revenue Distribution
![Distribution](charts/order_revenue_distribution.png)

Most orders are small (median $28.75); a long right tail comes from multi-unit apparel and electronics purchases.

## 4. Regional Comparison
![Regional comparison](charts/regional_comparison.png)

| region       |     sum |   mean |   median |   count |
|:-------------|--------:|-------:|---------:|--------:|
| North Campus | 1151.09 |  34.88 |    28    |      33 |
| South Campus | 1411.37 |  52.27 |    29.99 |      27 |

## Recommendations
1. Prioritise stock and promotions for **Apparel**.
2. Schedule staffing around the strongest days.
3. Bundle low-priced stationery with high-value items to lift average order value in the lower-performing region.

## Limitations
Synthetic data over only 8 days; patterns reflect the random generator, not real behaviour.
