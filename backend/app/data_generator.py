import numpy as np
from typing import Dict, Any

PERSONAS = [
    "Tech Enthusiast", "Budget-Conscious Parent", "Gaming Fanatic",
    "Fitness Buff", "Home Chef", "Bookworm", "Fashionista",
    "Outdoor Adventurer", "Pet Owner", "Music Lover",
    "Photography Hobbyist", "DIY Homeowner", "Traveler",
    "Yoga Practitioner", "Coffee Connoisseur", "Gardener",
    "Coding Professional", "Film Buff", "Art Collector",
    "Minimalist", "Gadget Early Adopter", "Collector",
    "Sustainability Advocate", "Remote Worker", "Student"
]

AGE_GROUPS = ["18-24", "25-34", "35-44", "45-54", "55+"]

PRODUCT_TEMPLATES = [
    ("Wireless Earbuds Pro", "Electronics", 49.99),
    ("Bluetooth Speaker", "Electronics", 29.99),
    ("USB-C Hub 7-in-1", "Electronics", 34.99),
    ("Mechanical Keyboard", "Electronics", 89.99),
    ("27in 4K Monitor", "Electronics", 349.99),
    ("Webcam 1080p", "Electronics", 59.99),
    ("Portable SSD 1TB", "Electronics", 109.99),
    ("Smartwatch Fitness Tracker", "Electronics", 199.99),
    ("Noise Cancelling Headphones", "Electronics", 149.99),
    ("Laptop Stand Adjustable", "Electronics", 39.99),
]
# Add more products to reach ~200
for i in range(10, 200):
    PRODUCT_TEMPLATES.append((f"Product {i+1}", "General", round(9.99 + i * 0.5, 2)))

NUM_PRODUCTS = len(PRODUCT_TEMPLATES)

PERSONA_PRODUCT_AFFINITIES = {
    "Tech Enthusiast": list(range(10)),
    "Gaming Fanatic": list(range(60, 70)),
    "Fitness Buff": list(range(30, 40)),
    "Home Chef": list(range(20, 30)),
    "Bookworm": list(range(10, 20)),
    "Fashionista": list(range(40, 50)),
    "Pet Owner": list(range(80, 90)),
    "Music Lover": list(range(70, 80)),
    "Gardener": list(range(90, 100)),
    "Coding Professional": list(range(0, 10)),
    "Sustainability Advocate": list(range(160, 170)),
}


def generate_synthetic_data(seed: int = 42) -> Dict[str, Any]:
    rng = np.random.default_rng(seed)

    users = []
    for i in range(500):
        persona = PERSONAS[i % len(PERSONAS)]
        age_group = AGE_GROUPS[i % len(AGE_GROUPS)]
        users.append({
            "user_id": f"user_{i+1:03d}",
            "persona": persona,
            "age_group": age_group,
        })

    products = []
    for i, (name, cat, price) in enumerate(PRODUCT_TEMPLATES):
        products.append({
            "product_id": f"prod_{i+1:03d}",
            "name": name,
            "category": cat,
            "price": price,
        })

    purchases = []
    purchase_id = 0
    for user in users:
        persona = user["persona"]
        affinities = PERSONA_PRODUCT_AFFINITIES.get(persona, list(range(NUM_PRODUCTS)))
        n_purchases = int(rng.integers(15, 46))
        for _ in range(n_purchases):
            if rng.random() < 0.6 and affinities:
                prod_idx = int(rng.choice(affinities))
            else:
                prod_idx = int(rng.integers(0, NUM_PRODUCTS))
            purchase_id += 1
            purchases.append({
                "purchase_id": f"p_{purchase_id:05d}",
                "user_id": user["user_id"],
                "product_id": f"prod_{prod_idx+1:03d}",
                "quantity": int(rng.integers(1, 4)),
                "price": PRODUCT_TEMPLATES[prod_idx][2],
            })

    return {
        "users": users,
        "products": products,
        "purchases": purchases,
    }