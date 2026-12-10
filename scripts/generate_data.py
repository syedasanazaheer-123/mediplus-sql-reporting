
import pandas as pd
import random
import sqlite3
import os

# Make data reproducible
random.seed(42)

# Create data folder
os.makedirs("data", exist_ok=True)

# Define channels and dates
channels = ["Search", "Social", "Email", "Walk-in"]

dates = pd.date_range(
    start="2026-12-01",
    end="2026-12-31"
)

# Generate 1000 visits
visits = []

for i in range(1, 1001):

    visit = {
        "visit_id": i,
        "date": random.choice(dates).strftime("%Y-%m-%d"),
        "channel": random.choices(
            channels,
            weights=[40, 30, 20, 10]
        )[0],
        "user_id": "U" + str(random.randint(101, 400))
    }

    visits.append(visit)

visits_df = pd.DataFrame(visits)

# Different order conversion rates
conversion_rates = {
    "Search": 0.10,
    "Social": 0.15,
    "Email": 0.35,
    "Walk-in": 0.25
}

# Generate orders
orders = []
order_id = 1

for visit in visits:

    rate = conversion_rates[visit["channel"]]

    if random.random() < rate:

        order = {
            "order_id": order_id,
            "visit_id": visit["visit_id"],
            "date": visit["date"],
            "channel": visit["channel"],
            "amount": random.randint(500, 5000),
            "user_id": visit["user_id"]
        }

        orders.append(order)
        order_id += 1

orders_df = pd.DataFrame(orders)

# Save CSV files
visits_df.to_csv("data/visits.csv", index=False)
orders_df.to_csv("data/orders.csv", index=False)

# Create SQLite database
connection = sqlite3.connect("data/mediplus.db")

visits_df.to_sql(
    "visits", connection, if_exists="replace", index=False
)

orders_df.to_sql(
    "orders", connection, if_exists="replace", index=False
)

connection.close()

# Display results
print("MediPlus database created successfully!")
print("Total visits:", len(visits_df))
print("Total orders:", len(orders_df))
print("Database and CSV files saved in data folder.")
