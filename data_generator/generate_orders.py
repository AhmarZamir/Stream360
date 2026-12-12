import pandas as pd
import random
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

random.seed(42)

products = {
    "Laptop": 85000,
    "Mobile": 45000,
    "Keyboard": 2500,
    "Mouse": 1500,
    "Monitor": 25000
}

cities = [
    "Karachi",
    "Sukkur",
    "Lahore",
    "Islamabad",
    "Hyderabad"
]

statuses = [
    "completed",
    "pending",
    "cancelled"
]

orders = []

for i in range(1, 1001):

    product = random.choice(list(products.keys()))

    order = {
        "order_id": i,
        "customer_id": random.randint(1, 30),
        "product": product,
        "quantity": random.randint(1, 5),
        "unit_price": products[product],
        "city": random.choice(cities),
        "status": random.choice(statuses),
        "order_date": datetime.now().isoformat(),
        "payment_method": random.choice(["cash on delivery", "card", "bank transfer"])
    }

    orders.append(order)

df = pd.DataFrame(orders)

# Introduce intentional data quality problems
df.loc[5, "quantity"] = -2
df.loc[10, "city"] = None
df.loc[15, "status"] = " COMPLETED "

# Introduce a duplicate record
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

output_path = RAW_DIR / "orders.csv"

df.to_csv(output_path, index=False)

print(f"Generated {len(df)} order records.")
print(f"Data saved to: {output_path}")