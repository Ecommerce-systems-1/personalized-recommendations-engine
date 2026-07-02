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
    # Electronics (0-19)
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
    ("Wireless Charging Pad", "Electronics", 24.99),
    ("Smart LED Desk Lamp", "Electronics", 44.99),
    ("Raspberry Pi 5 Starter Kit", "Electronics", 79.99),
    ("4K Action Camera", "Electronics", 189.99),
    ("E-Ink Reading Tablet", "Electronics", 249.99),
    ("Smart Power Strip", "Electronics", 29.99),
    ("Portable Projector Mini", "Electronics", 129.99),
    ("USB Microphone Condenser", "Electronics", 69.99),
    ("Dual Monitor Arm", "Electronics", 54.99),
    ("NFC Card Writer Kit", "Electronics", 19.99),
    # Gaming (20-39)
    ("Gaming Controller Pro", "Gaming", 59.99),
    ("RGB Gaming Mouse", "Gaming", 44.99),
    ("Gaming Headset 7.1", "Gaming", 79.99),
    ("Mechanical Gaming Keyboard TKL", "Gaming", 119.99),
    ("Gaming Chair Ergonomic", "Gaming", 299.99),
    ("PS5 Controller Charging Dock", "Gaming", 29.99),
    ("Gaming Capture Card 4K", "Gaming", 149.99),
    ("Portable Game Console Case", "Gaming", 19.99),
    ("Gaming Desk Mat XL", "Gaming", 24.99),
    ("Steam Gift Card $50", "Gaming", 50.00),
    ("VR Headset Stand", "Gaming", 34.99),
    ("Nintendo Switch Joy-Con Grip", "Gaming", 14.99),
    ("Gaming Monitor 144Hz 27in", "Gaming", 279.99),
    ("PC Cooling Fan RGB", "Gaming", 22.99),
    ("Retro Arcade Stick", "Gaming", 49.99),
    ("Gaming Router Wi-Fi 6", "Gaming", 189.99),
    ("Controller Thumb Grips Pack", "Gaming", 9.99),
    ("Gaming Glasses Blue Light", "Gaming", 29.99),
    ("Lap Gaming Desk", "Gaming", 44.99),
    ("Game Soundtrack Vinyl Box Set", "Gaming", 64.99),
    # Fitness (40-59)
    ("Resistance Band Set", "Fitness", 24.99),
    ("Yoga Mat Premium", "Fitness", 39.99),
    ("Adjustable Dumbbell 20kg", "Fitness", 149.99),
    ("Pull-Up Bar Doorframe", "Fitness", 34.99),
    ("Foam Roller Deep Tissue", "Fitness", 19.99),
    ("Jump Rope Speed", "Fitness", 14.99),
    ("Kettlebell 16kg", "Fitness", 44.99),
    ("Heart Rate Monitor Chest Strap", "Fitness", 54.99),
    ("Running Belt Waist Pack", "Fitness", 17.99),
    ("Protein Shaker Bottle 750ml", "Fitness", 12.99),
    ("Ab Wheel Roller", "Fitness", 16.99),
    ("Gym Bag Duffel 40L", "Fitness", 39.99),
    ("Non-Slip Workout Gloves", "Fitness", 19.99),
    ("Balance Board Wobble", "Fitness", 29.99),
    ("Massage Gun Percussion", "Fitness", 89.99),
    ("Ankle Weights 2kg Pair", "Fitness", 22.99),
    ("Exercise Mat Foldable", "Fitness", 34.99),
    ("Hydration Backpack 2L", "Fitness", 44.99),
    ("Gymnastic Rings Wooden", "Fitness", 29.99),
    ("Treadmill Under Desk", "Fitness", 249.99),
    # Kitchen (60-79)
    ("Cast Iron Skillet 12in", "Kitchen", 34.99),
    ("Instant-Read Thermometer", "Kitchen", 19.99),
    ("Silicone Spatula Set 5pc", "Kitchen", 14.99),
    ("Pour-Over Coffee Dripper", "Kitchen", 24.99),
    ("Chef Knife 8in German Steel", "Kitchen", 59.99),
    ("Cutting Board Bamboo Large", "Kitchen", 29.99),
    ("Stand Mixer 4.5qt", "Kitchen", 249.99),
    ("Air Fryer 5.5L", "Kitchen", 79.99),
    ("Immersion Blender 500W", "Kitchen", 44.99),
    ("Spice Rack Organizer 24-jar", "Kitchen", 27.99),
    ("Dutch Oven 5.5qt Enameled", "Kitchen", 89.99),
    ("Mandoline Slicer Adjustable", "Kitchen", 34.99),
    ("Beeswax Wraps 6-Pack", "Kitchen", 16.99),
    ("Coffee Grinder Burr Manual", "Kitchen", 39.99),
    ("Meal Prep Containers 10-Set", "Kitchen", 22.99),
    ("Pasta Maker Hand-Crank", "Kitchen", 54.99),
    ("Kitchen Scale Digital 5kg", "Kitchen", 17.99),
    ("Bread Proofing Basket Set", "Kitchen", 24.99),
    ("Sous Vide Precision Cooker", "Kitchen", 99.99),
    ("Silicone Baking Mat 2-Pack", "Kitchen", 13.99),
    # Books & Learning (80-99)
    ("Clean Code by Robert Martin", "Books", 44.99),
    ("Designing Data-Intensive Apps", "Books", 54.99),
    ("The Psychology of Money", "Books", 18.99),
    ("Atomic Habits by James Clear", "Books", 16.99),
    ("System Design Interview Vol 2", "Books", 39.99),
    ("Deep Work by Cal Newport", "Books", 17.99),
    ("The Pragmatic Programmer", "Books", 49.99),
    ("Sapiens by Yuval Noah Harari", "Books", 15.99),
    ("Thinking Fast and Slow", "Books", 17.99),
    ("Building Microservices 2nd Ed", "Books", 59.99),
    ("Zero to One by Peter Thiel", "Books", 14.99),
    ("The Art of War Illustrated", "Books", 12.99),
    ("Gödel Escher Bach", "Books", 22.99),
    ("A Brief History of Time", "Books", 13.99),
    ("The Manager's Path", "Books", 44.99),
    ("Introduction to Algorithms", "Books", 89.99),
    ("The DevOps Handbook", "Books", 49.99),
    ("Never Split the Difference", "Books", 16.99),
    ("The Mom Test", "Books", 14.99),
    ("Staff Engineer by Will Larson", "Books", 29.99),
    # Fashion (100-119)
    ("Slim Fit Chino Pants", "Fashion", 49.99),
    ("Merino Wool Crew Neck Sweater", "Fashion", 79.99),
    ("Minimalist Leather Watch", "Fashion", 129.99),
    ("Canvas Tote Bag Natural", "Fashion", 24.99),
    ("Oxford Button-Down Shirt", "Fashion", 44.99),
    ("Raw Denim Jeans Straight", "Fashion", 89.99),
    ("Leather Bifold Wallet", "Fashion", 39.99),
    ("Polarized Sunglasses", "Fashion", 34.99),
    ("Chelsea Boots Leather", "Fashion", 149.99),
    ("Silk Scarf Printed", "Fashion", 54.99),
    ("Recycled Fleece Jacket", "Fashion", 69.99),
    ("Linen Shirt Short Sleeve", "Fashion", 42.99),
    ("Cashmere Beanie", "Fashion", 49.99),
    ("Crossbody Bag Vegan Leather", "Fashion", 59.99),
    ("Running Sneakers Lightweight", "Fashion", 99.99),
    ("Tailored Blazer Navy", "Fashion", 159.99),
    ("Bamboo Socks 6-Pack", "Fashion", 19.99),
    ("Trench Coat Classic", "Fashion", 199.99),
    ("Slip-On Loafers Canvas", "Fashion", 44.99),
    ("Striped Breton Top", "Fashion", 34.99),
    # Outdoors (120-139)
    ("Hiking Poles Collapsible", "Outdoors", 49.99),
    ("Camping Hammock Lightweight", "Outdoors", 34.99),
    ("Headlamp 500 Lumens", "Outdoors", 29.99),
    ("Trekking Backpack 45L", "Outdoors", 129.99),
    ("Sleeping Bag -10°C", "Outdoors", 89.99),
    ("Waterproof Trail Running Shoes", "Outdoors", 119.99),
    ("Camp Stove Compact Canister", "Outdoors", 44.99),
    ("Solar Lantern Collapsible", "Outdoors", 24.99),
    ("Dry Bag 20L Waterproof", "Outdoors", 19.99),
    ("Bear Canister 700 cu in", "Outdoors", 79.99),
    ("Trekking Gaiters Low", "Outdoors", 34.99),
    ("Bouldering Crash Pad", "Outdoors", 179.99),
    ("Navigation Compass Silva", "Outdoors", 22.99),
    ("Emergency Bivvy Sack", "Outdoors", 14.99),
    ("Titanium Spork Set", "Outdoors", 12.99),
    ("Tarp Shelter Silnylon", "Outdoors", 64.99),
    ("Water Filter Straw", "Outdoors", 29.99),
    ("Fire Starter Ferro Rod", "Outdoors", 9.99),
    ("Packable Down Jacket", "Outdoors", 99.99),
    ("Trekking Sandals Adjustable", "Outdoors", 59.99),
    # Pets (140-159)
    ("Interactive Laser Cat Toy", "Pets", 14.99),
    ("Orthopedic Dog Bed Large", "Pets", 69.99),
    ("Slow Feeder Dog Bowl", "Pets", 17.99),
    ("Cat Tree 6-Level", "Pets", 89.99),
    ("Retractable Dog Leash 5m", "Pets", 22.99),
    ("Self-Cleaning Litter Box", "Pets", 149.99),
    ("Dog Backpack Carrier 20kg", "Pets", 54.99),
    ("Puppy Training Pads 100pk", "Pets", 24.99),
    ("Stainless Pet Food Storage", "Pets", 34.99),
    ("Chew Toy Rope Knot", "Pets", 9.99),
    ("GPS Pet Tracker Waterproof", "Pets", 79.99),
    ("Bird Cage Stainless 60cm", "Pets", 119.99),
    ("Aquarium Starter Kit 30L", "Pets", 64.99),
    ("Dog Grooming Clippers", "Pets", 44.99),
    ("Calming Pet Bed Donut", "Pets", 39.99),
    ("Cat Tunnel Crinkle", "Pets", 19.99),
    ("Tick Remover Hook Set", "Pets", 7.99),
    ("Rabbit Hay Rack Feeder", "Pets", 12.99),
    ("Portable Pet Water Bottle", "Pets", 16.99),
    ("Heated Pet Blanket", "Pets", 34.99),
    # Music (160-179)
    ("Ukulele Concert Size", "Music", 59.99),
    ("Guitar Capo Spring", "Music", 12.99),
    ("MIDI Keyboard 25-Key", "Music", 79.99),
    ("Vinyl Record Cleaning Kit", "Music", 24.99),
    ("Drumstick Set 5A Maple", "Music", 14.99),
    ("Audio Interface 2-in/2-out", "Music", 119.99),
    ("Guitar Strap Leather", "Music", 22.99),
    ("Metronome Digital Clip", "Music", 17.99),
    ("Sheet Music Stand Folding", "Music", 29.99),
    ("Kalimba 17-Key Mahogany", "Music", 34.99),
    ("Studio Monitor Headphones", "Music", 149.99),
    ("Bass Guitar Strings Set", "Music", 12.99),
    ("Sustain Pedal Keyboard", "Music", 19.99),
    ("Portable DAC Amplifier", "Music", 89.99),
    ("Harmonica Key of C", "Music", 24.99),
    ("Instrument Cable 3m TS-TS", "Music", 14.99),
    ("Soundproof Foam Panels 12pk", "Music", 39.99),
    ("Portable Recorder 4-Track", "Music", 199.99),
    ("Piano Bench Adjustable", "Music", 54.99),
    ("Violin Rosin Natural", "Music", 9.99),
    # Gardening (180-199)
    ("Pruning Shears Bypass", "Gardening", 22.99),
    ("Raised Bed Planter 120x60cm", "Gardening", 79.99),
    ("Soil Moisture Meter", "Gardening", 14.99),
    ("Heirloom Tomato Seed Pack", "Gardening", 7.99),
    ("Compost Bin 300L", "Gardening", 59.99),
    ("Garden Kneeler Foam", "Gardening", 19.99),
    ("Drip Irrigation Kit 50-Plant", "Gardening", 44.99),
    ("Trowel & Fork Set Stainless", "Gardening", 24.99),
    ("Plant Labels Bamboo 100pk", "Gardening", 9.99),
    ("Grow Light Full Spectrum LED", "Gardening", 49.99),
    ("Watering Can Copper 8L", "Gardening", 34.99),
    ("Seed Starting Tray 72-Cell", "Gardening", 12.99),
    ("Garden Gloves Thorn-Proof", "Gardening", 16.99),
    ("Rain Gauge Stainless", "Gardening", 17.99),
    ("Worm Farm Composter", "Gardening", 69.99),
    ("Herb Spiral Planter Kit", "Gardening", 54.99),
    ("Bamboo Trellis Set 4pk", "Gardening", 22.99),
    ("pH Test Kit Soil & Water", "Gardening", 13.99),
    ("Garden Hose Expandable 30m", "Gardening", 39.99),
    ("Strawberry Hanging Basket", "Gardening", 19.99),
]

NUM_PRODUCTS = len(PRODUCT_TEMPLATES)

PERSONA_PRODUCT_AFFINITIES = {
    "Tech Enthusiast":        list(range(0, 20)),    # Electronics
    "Gadget Early Adopter":   list(range(0, 20)),    # Electronics
    "Coding Professional":    list(range(0, 20)) + list(range(80, 100)),  # Electronics + Books
    "Remote Worker":          list(range(0, 20)),    # Electronics
    "Gaming Fanatic":         list(range(20, 40)),   # Gaming
    "Fitness Buff":           list(range(40, 60)),   # Fitness
    "Yoga Practitioner":      list(range(40, 60)),   # Fitness
    "Home Chef":              list(range(60, 80)),   # Kitchen
    "Coffee Connoisseur":     list(range(60, 80)),   # Kitchen
    "Bookworm":               list(range(80, 100)),  # Books
    "Student":                list(range(80, 100)),  # Books
    "Fashionista":            list(range(100, 120)), # Fashion
    "Minimalist":             list(range(100, 120)), # Fashion
    "Outdoor Adventurer":     list(range(120, 140)), # Outdoors
    "Traveler":               list(range(120, 140)), # Outdoors
    "Pet Owner":              list(range(140, 160)), # Pets
    "Music Lover":            list(range(160, 180)), # Music
    "Gardener":               list(range(180, 200)), # Gardening
    "Sustainability Advocate":list(range(180, 200)) + list(range(120, 140)),  # Gardening + Outdoors
    "Photography Hobbyist":   list(range(0, 20)),   # Electronics
    "DIY Homeowner":          list(range(60, 80)) + list(range(180, 200)),
    "Film Buff":              list(range(80, 100)),  # Books/media
    "Art Collector":          list(range(100, 120)), # Fashion/aesthetics
    "Collector":              list(range(160, 180)), # Music
    "Budget-Conscious Parent":list(range(40, 60)) + list(range(140, 160)),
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