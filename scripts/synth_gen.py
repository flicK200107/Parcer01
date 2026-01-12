import json
import os
import random

# Mocking a simple synthetic data generator
# In a real scenario, this would use an LLM prompt to generate realistic content

def generate_exposure():
    usages = ["Office", "Warehouse", "Retail", "Industrial"]
    cities = ["Munich", "Berlin", "Hamburg", "Frankfurt", "Stuttgart"]
    features = ["High-speed internet", "Modern ventilation", "Underground parking", "Central location", "Freight elevator"]
    
    obj_id = f"OBJ-{random.randint(1000, 9999)}"
    usage = random.choice(usages)
    city = random.choice(cities)
    area = random.randint(50, 5000)
    price = random.randint(10, 45)  # EUR/sqm
    
    data = {
        "object_id": obj_id,
        "address": f"{random.randint(1, 100)} Street Name, {city}",
        "usage": usage,
        "area": area,
        "price_sqm": price,
        "total_price": area * price,
        "available_from": "2026-05-01",
        "features": random.sample(features, k=2),
        "description": f"A high-quality {usage.lower()} space located in the heart of {city}. Ideal for growing businesses.",
        "confidence": 1.0
    }
    return data

def main():
    dataset_path = "data/synthetic_dataset.jsonl"
    os.makedirs("data", exist_ok=True)
    
    with open(dataset_path, "w") as f:
        for _ in range(100):
            exposure = generate_exposure()
            f.write(json.dumps(exposure) + "\n")
            
    print(f"Generated 100 synthetic exposures in {dataset_path}")

if __name__ == "__main__":
    main()
