import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    BASE_DIR / "data/processed/orders.csv"
)

# Only completed orders contribute to our sales metric
completed_orders = df[
    df["status"] == "completed"
]

# Calculate sales by city
sales_by_city = (
    completed_orders
    .groupby("city", as_index=False)["total_amount"]
    .sum()
    .rename(columns={"total_amount": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)

sales_by_product = (
    completed_orders
    .groupby("product", as_index=False)["total_amount"]
    .sum()
    .rename(columns={"total_amount": "total_revenue"})
    .sort_values("total_revenue", ascending=False)
)



analytics_dir = BASE_DIR / "data/analytics"

analytics_dir.mkdir(parents=True, exist_ok=True)

sales_by_city.to_csv(
    analytics_dir / "sales_by_city.csv",
    index=False
)

sales_by_product.to_csv(
    analytics_dir / "sales_by_product.csv",
    index=False
)

print("Sales by City:")
print(sales_by_city)

print(
    "Total Revenue:",
    completed_orders["total_amount"].sum()
)