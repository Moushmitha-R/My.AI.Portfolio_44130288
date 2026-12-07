import json
import os
import random
from datetime import datetime, timedelta

os.makedirs("data", exist_ok=True)

customers = [f"CUST_{i:03d}" for i in range(1, 26)]  # 25 regular customers
categories = ["Grocery", "Travel", "Electronics", "Dining", "Pharmacy", "Fuel", "Online Retail"]
cities = ["Chennai", "Bengaluru", "Mumbai", "Delhi", "Hyderabad", "Pune"]
home_city_map = {c: random.choice(cities) for c in customers}

dataset = []
base_time = datetime(2026, 12, 7, 8, 0, 0)

# 1. Generate 195 standard + suspicious transactions across 25 customers
for i in range(1, 196):
    cust = random.choice(customers)
    home = home_city_map[cust]
    
    # ~15% chance of city mismatch
    txn_city = home if random.random() > 0.15 else random.choice([c for c in cities if c != home])
    
    # ~15% chance of night-time purchase (00:00 to 04:59)
    if random.random() < 0.15:
        hour = random.randint(0, 4)
    else:
        hour = random.randint(8, 22)
        
    ts = (base_time + timedelta(days=random.randint(0, 5))).replace(
        hour=hour, minute=random.randint(0, 59), second=random.randint(0, 59)
    )
    
    # ~10% chance of high spike amount
    amount = round(random.uniform(15000, 45000), 2) if random.random() < 0.10 else round(random.uniform(200, 2500), 2)
    
    dataset.append({
        "txn_id": f"TXN{i:03d}",
        "customer_id": cust,
        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
        "amount": amount,
        "merchant_category": random.choice(categories),
        "city": txn_city,
        "home_city": home
    })

# 2. Edge Case A: Customer with ONLY ONE transaction (CUST_SINGLE)
dataset.append({
    "txn_id": "TXN196",
    "customer_id": "CUST_SINGLE",
    "timestamp": "2026-12-07 14:30:00",
    "amount": 5000.00,
    "merchant_category": "Electronics",
    "city": "Chennai",
    "home_city": "Chennai"
})

# 3. Edge Case B: Customer with a transaction EXACTLY at 5x average threshold (CUST_EXACT)
# If txns are 100, 100, 100, and 1700 -> sum = 2000, count = 4, avg = 500 -> 5x avg = 2500.
# Let's make 3 txns of 200 and 1 txn of 2600 -> sum = 3200, avg = 800, 5x avg = 4000 (not flagged).
# Better: 4 txns of 100 + 1 txn of 2100 -> sum = 2500, count = 5, avg = 500, 5x avg = 2500.
# Exact boundary test: 3 txns of 400 + 1 txn of 6800 -> sum = 8000, avg = 2000, 5x = 10000.
# Exact 5x match: 4 txns of 200 (800) + 1 txn of 4200 = 5000 / 5 = 1000 avg -> 5x = 5000.
# Simplest exact 5x: 9 txns of 500 (4500) + 1 txn of 5500 = 10000 / 10 = 1000 avg.
# Even simpler: 3 txns of 200 (600) + 1 txn of 3400 = 4000 / 4 = 1000 avg.
# Mathematical exactness: Let 4 txns be 100 (400) and 1 txn be X such that X = 5 * ((400 + X)/5) -> X = 400 + X (impossible unless 400=0).
# Wait: If N=5, avg = (sum_others + X)/5. We want X = 5 * avg = sum_others + X -> only if sum_others = 0.
# If rule is "amount > 5x average INCLUDING current txn", X can never equal 5x average if others > 0!
# If rule is "amount > 5x customer's historical average (excluding current)" OR overall average:
# Let's set 3 txns of 1000.00 (avg = 1000) and 1 txn of 5000.00 (exact 5x of historical 1000) for CUST_EXACT:
exact_txns = [
    ("TXN197", "2026-12-07 10:00:00", 1000.00),
    ("TXN198", "2026-12-07 11:00:00", 1000.00),
    ("TXN199", "2026-12-07 12:00:00", 1000.00),
    ("TXN200", "2026-12-07 13:00:00", 5000.00),  # Exact 5x of prior 1000 avg
]
for tid, tstamp, amt in exact_txns:
    dataset.append({
        "txn_id": tid,
        "customer_id": "CUST_EXACT",
        "timestamp": tstamp,
        "amount": amt,
        "merchant_category": "Grocery",
        "city": "Mumbai",
        "home_city": "Mumbai"
    })

with open("data/dataset.json", "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=2)

print(f"Success! Created {len(dataset)} records in data/dataset.json")