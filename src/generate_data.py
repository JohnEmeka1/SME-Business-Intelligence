
import pandas as pd
import numpy as np
import random
from pathlib import Path
from datetime import datetime

# Make the data reproducible
random.seed(42)
np.random.seed(42)

# Create the data folder path
Data_path = Path(__file__).resolve().parent.parent / "data"
Data_path.mkdir(parents=True, exist_ok=True)

# Nigerian names and locations
first_names = [
    "Chinedu", "Amina", "Tunde", "Ngozi", "Emeka",
    "Fatima", "Chukwuemeka", "Adaeze", "Ibrahim", "Bola",
    "Uche", "Zainab", "Oluwaseun", "Kelechi", "Maryam",
    "David", "Grace", "Samuel", "Esther", "Daniel"
]

last_names = [
    "Okafor", "Adeyemi", "Ibrahim", "Nwosu", "Bello",
    "Eze", "Okeke", "Abdullahi", "Adebayo", "Balogun",
    "Chukwu", "Yusuf", "Obi", "Olawale", "Mohammed",
    "Johnson", "Ogunleye", "Onyeka", "Agu", "Usman"
]

locations = [
    "Ikeja", "Lekki", "Surulere", "Yaba", "Victoria Island",
    "Wuse", "Garki", "Port Harcourt", "Enugu", "Kano"
]

# --------------------------------------------------
# 1. CUSTOMERS
# --------------------------------------------------
num_customers = 500

customers = pd.DataFrame({
    "customer_id": [f"CUST{i:04d}" for i in range(1, num_customers + 1)],
    "first_name": random.choices(first_names, k=num_customers),
    "last_name": random.choices(last_names, k=num_customers),
    "gender": random.choices(["Male", "Female"], k=num_customers),
    "age": np.random.randint(18, 66, size=num_customers),
    "phone": [
        f"080{random.randint(10000000, 99999999)}"
        for _ in range(num_customers)
    ],
    "email": [f"customer{i}@example.com" for i in range(1, num_customers + 1)],
    "location": random.choices(locations, k=num_customers),
    "registration_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2023-01-01", "2026-09-30"),
            size=num_customers
        )
    ).date
})

customers.to_csv(Data_path / "customers.csv", index=False)


# --------------------------------------------------
# 2. PRODUCTS
# --------------------------------------------------
product_catalog = [
    ("Laptop", "Computing", "HP", 450000, 600000),
    ("Laptop", "Computing", "Lenovo", 420000, 570000),
    ("Laptop", "Computing", "Dell", 500000, 680000),
    ("Smartphone", "Mobile Phones", "Samsung", 250000, 330000),
    ("Smartphone", "Mobile Phones", "Apple", 650000, 800000),
    ("Smartphone", "Mobile Phones", "Tecno", 120000, 165000),
    ("Smartphone", "Mobile Phones", "Infinix", 130000, 175000),
    ("Tablet", "Computing", "Samsung", 180000, 240000),
    ("Monitor", "Accessories", "Dell", 100000, 145000),
    ("Keyboard", "Accessories", "Logitech", 12000, 20000),
    ("Mouse", "Accessories", "Logitech", 8000, 14000),
    ("Headphones", "Accessories", "Sony", 35000, 55000),
    ("Printer", "Office Equipment", "HP", 90000, 125000),
    ("Power Bank", "Accessories", "Oraimo", 15000, 25000),
    ("Router", "Networking", "TP-Link", 22000, 35000),
    ("Smartwatch", "Wearables", "Apple", 180000, 250000),
    ("Smartwatch", "Wearables", "Oraimo", 25000, 40000),
    ("Television", "Home Electronics", "Samsung", 300000, 420000),
    ("Television", "Home Electronics", "LG", 280000, 390000),
    ("Speaker", "Accessories", "JBL", 50000, 75000),
    ("External Hard Drive", "Storage", "Seagate", 45000, 65000),
    ("Flash Drive", "Storage", "SanDisk", 5000, 9000),
    ("SSD", "Storage", "Samsung", 60000, 85000),
    ("Webcam", "Accessories", "Logitech", 30000, 45000),
    ("Microphone", "Accessories", "Fifine", 25000, 40000),
    ("UPS", "Power Equipment", "APC", 70000, 100000),
    ("Projector", "Office Equipment", "Epson", 250000, 340000),
    ("Gaming Console", "Gaming", "Sony", 450000, 600000),
    ("Game Controller", "Gaming", "Sony", 45000, 65000),
    ("USB Hub", "Accessories", "Anker", 10000, 18000)
]

products = pd.DataFrame([
    {
        "product_id": f"PROD{i:03d}",
        "product_name": item[0],
        "category": item[1],
        "brand": item[2],
        "cost_price": item[3],
        "selling_price": item[4],
        "supplier": random.choice([
            "Lagos Digital Supplies",
            "Abuja Tech Distributors",
            "West Africa Electronics",
            "Naija Gadget Wholesale"
        ])
    }
    for i, item in enumerate(product_catalog, start=1)
])

products.to_csv(Data_path / "products.csv", index=False)


# --------------------------------------------------
# 3. STORES
# --------------------------------------------------
store_records = [
    ("STORE001", "TechHub Ikeja", "Computer Village", "Ikeja", "Lagos"),
    ("STORE002", "TechHub Lekki", "Lekki Phase 1", "Lekki", "Lagos"),
    ("STORE003", "TechHub Abuja", "Wuse 2", "Abuja", "FCT"),
    ("STORE004", "TechHub Port Harcourt", "GRA", "Port Harcourt", "Rivers"),
    ("STORE005", "TechHub Enugu", "Independence Layout", "Enugu", "Enugu")
]

stores = pd.DataFrame([
    {
        "store_id": record[0],
        "store_name": record[1],
        "location": record[2],
        "city": record[3],
        "state": record[4],
        "opening_date": pd.Timestamp("2022-01-01")
        + pd.Timedelta(days=random.randint(0, 1000))
    }
    for record in store_records
])

stores.to_csv(Data_path / "stores.csv", index=False)


# --------------------------------------------------
# 4. MARKETING CAMPAIGNS
# --------------------------------------------------
channels = ["Social Media", "Email", "Radio", "Google Ads", "Influencer"]

campaigns = pd.DataFrame([
    {
        "campaign_id": f"CAMP{i:03d}",
        "campaign_name": f"{random.choice(channels)} Campaign {i}",
        "channel": random.choice(channels),
        "start_date": pd.Timestamp("2025-01-01")
        + pd.Timedelta(days=30 * (i - 1)),
        "end_date": pd.Timestamp("2025-01-01")
        + pd.Timedelta(days=30 * (i - 1) + 14),
        "budget": budget,
        "spend": round(budget * random.uniform(0.65, 1.0), 2)
    }
    for i, budget in enumerate(
        [150000, 200000, 120000, 250000, 180000,
         300000, 175000, 220000, 140000, 280000,
         160000, 210000, 190000, 260000, 230000],
        start=1
    )
])

campaigns.to_csv(Data_path / "marketing_campaigns.csv", index=False)


# --------------------------------------------------
# 5. ORDERS
# --------------------------------------------------
num_orders = 2000
order_dates = pd.to_datetime(
    np.random.choice(
        pd.date_range("2024-01-01", "2026-09-30"),
        size=num_orders
    )
).date

orders = pd.DataFrame({
    "order_id": [f"ORD{i:05d}" for i in range(1, num_orders + 1)],
    "customer_id": random.choices(customers["customer_id"].tolist(), k=num_orders),
    "store_id": random.choices(stores["store_id"].tolist(), k=num_orders),
    "order_date": order_dates,
    "payment_method": random.choices(
        ["Card", "Bank Transfer", "Cash", "USSD"],
        weights=[30, 40, 15, 15],
        k=num_orders
    )
})

orders.to_csv(Data_path / "orders.csv", index=False)


# --------------------------------------------------
# 6. ORDER ITEMS
# --------------------------------------------------
order_item_records = []
item_counter = 1

for order_id in orders["order_id"]:
    number_of_items = random.randint(1, 4)
    chosen_products = random.sample(
        products["product_id"].tolist(),
        number_of_items
    )

    for product_id in chosen_products:
        product = products.loc[
            products["product_id"] == product_id
        ].iloc[0]

        order_item_records.append({
            "order_item_id": f"ITEM{item_counter:06d}",
            "order_id": order_id,
            "product_id": product_id,
            "quantity": random.randint(1, 3),
            "unit_price": float(product["selling_price"]),
            "discount": random.choice([0, 0, 0, 0.05, 0.10, 0.15])
        })

        item_counter += 1

order_items = pd.DataFrame(order_item_records)
order_items.to_csv(Data_path / "order_items.csv", index=False)


# --------------------------------------------------
# 7. SUMMARY
# --------------------------------------------------
datasets = {
    "customers": customers,
    "products": products,
    "stores": stores,
    "marketing_campaigns": campaigns,
    "orders": orders,
    "order_items": order_items
}

print("\n SME Business Intelligence - DATA GENERATION SUMMARY")
print("=" * 50)

for name, dataframe in datasets.items():
    print(f"{name}.csv: {len(dataframe):,} rows")

print(f"\nCSV files saved in: {Data_path}")
print("All six datasets generated successfully!")

