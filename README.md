# Week 03 - Executive Report for a Campus Store

Synthetic-data analysis: 60 orders, 8 days, 3 categories (Stationery, Apparel, Electronics), 2 regions.

## Structure
```
week-03/
  analyze.py                 # generates data, charts, report
  report.md                  # executive report
  data/campus_store_sales.csv
  charts/*.png               # 4 charts
```

## Run
```bash
pip install pandas numpy matplotlib tabulate
python analyze.py
```
Python 3.9+. No paid tools; data is generated in code (seed 42), so results are reproducible.

## Observations
- One category dominates revenue; daily totals are volatile on a small sample.
- Order values are right-skewed; regions differ modestly in average order value.

## Limitations
Fictional data, short period, no seasonality or promotions modelled.
