import json
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('nl_BE')  # Nederlandse Belgische locale voor realistische namen/adressen

# ----------------------------
# Klanten genereren
# ----------------------------
klanten = []
for i in range(1, 501):
    klant = {
        "klant_id": i,
        "naam": fake.name(),
        "email": fake.email(),
        "stad": fake.city()
    }
    klanten.append(klant)

with open("klanten.json", "w", encoding="utf-8") as f:
    json.dump(klanten, f, ensure_ascii=False, indent=2)

# ----------------------------
# Producten genereren
# ----------------------------

merken = ["Samsung", "Apple", "Logitech", "Dell", "HP", "Lenovo", "Asus", "Sony"]

product_types = [
    "Laptop", "Smartphone", "Monitor", "Muis", "Toetsenbord",
    "Tablet", "Printer", "Router", "Webcam", "Headset",
    "SSD", "Powerbank", "Microfoon"
]

# Alle combinaties maken
alle_producten = []

for merk in merken:
    for product in product_types:
        alle_producten.append(f"{merk} {product}")

# Random 100 unieke kiezen
gekozen_producten = random.sample(alle_producten, 100)

producten = []

for i, naam in enumerate(gekozen_producten, start=1):
    product = {
        "product_id": i,
        "naam": naam,
        "prijs": round(random.uniform(5.0, 999.0), 2),
        "voorraad": random.randint(0, 100)
    }
    producten.append(product)

with open("producten.json", "w", encoding="utf-8") as f:
    json.dump(producten, f, ensure_ascii=False, indent=2)

# ----------------------------
# Bestellingen genereren
# ----------------------------
bestellingen = []
start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 3, 8)

for i in range(1, 1001):
    random_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    bestelling = {
        "bestelling_id": i,
        "klant_id": random.randint(1, 500),
        "product_id": random.randint(1, 100),
        "aantal": random.randint(1, 5),
        "datum": random_date.strftime("%Y-%m-%d")
    }
    bestellingen.append(bestelling)

with open("bestellingen.json", "w", encoding="utf-8") as f:
    json.dump(bestellingen, f, ensure_ascii=False, indent=2)

print("JSON-bestanden zijn succesvol gegenereerd!")