import json
import mysql.connector

# ----------------------------
# Database connectie
# ----------------------------
conn = mysql.connector.connect(
    host="192.168.0.35",
    user="frank027",
    password="Ihve1108&",
    database="webshop_db"
)

# cursor aanmaken
cursor = conn.cursor()

# ----------------------------
# Tabellen eerst leegmaken
# ----------------------------
# Let op volgorde vanwege FK: bestellingen eerst, dan klanten/producten
cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")  # FK tijdelijk uitschakelen
cursor.execute("TRUNCATE TABLE bestellingen;")
cursor.execute("TRUNCATE TABLE klanten;")
cursor.execute("TRUNCATE TABLE producten;")
cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")  # FK weer aan

conn.commit()
print("Tabellen zijn geleegd.")

# ----------------------------
# JSON-bestanden inlezen
# ----------------------------
with open("klanten.json", "r", encoding="utf-8") as f:
    klanten = json.load(f)

with open("producten.json", "r", encoding="utf-8") as f:
    producten = json.load(f)

with open("bestellingen.json", "r", encoding="utf-8") as f:
    bestellingen = json.load(f)

# ----------------------------
# Data invoegen
# ----------------------------
# Klanten
klant_sql = "INSERT INTO klanten (klant_id, naam, email, stad) VALUES (%s, %s, %s, %s)"
for k in klanten:
    cursor.execute(klant_sql, (k['klant_id'], k['naam'], k['email'], k['stad']))
conn.commit()
print(f"{len(klanten)} klanten toegevoegd.")

# Producten
product_sql = "INSERT INTO producten (product_id, naam, prijs, voorraad) VALUES (%s, %s, %s, %s)"
for p in producten:
    cursor.execute(product_sql, (p['product_id'], p['naam'], p['prijs'], p['voorraad']))
conn.commit()
print(f"{len(producten)} producten toegevoegd.")

# Bestellingen
bestelling_sql = "INSERT INTO bestellingen (bestelling_id, klant_id, product_id, aantal, datum) VALUES (%s, %s, %s, %s, %s)"
for b in bestellingen:
    cursor.execute(bestelling_sql, (b['bestelling_id'], b['klant_id'], b['product_id'], b['aantal'], b['datum']))
conn.commit()
print(f"{len(bestellingen)} bestellingen toegevoegd.")

# ----------------------------
# Afsluiten
# ----------------------------
cursor.close()
conn.close()
print("Database update voltooid.")