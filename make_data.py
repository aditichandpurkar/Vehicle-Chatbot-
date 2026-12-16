import random
import sqlite3

random.seed(42)  # same data every time you run it

MODELS = [
    # brand, model, body_type, base_price_lakh, seats
    ("Hyundai", "Creta", "SUV", 11, 5),
    ("Hyundai", "Venue", "SUV", 8, 5),
    ("Hyundai", "i20", "Hatchback", 7, 5),
    ("Tata", "Nexon", "SUV", 8, 5),
    ("Tata", "Punch", "SUV", 6, 5),
    ("Tata", "Tiago", "Hatchback", 5, 5),
    ("Maruti", "Swift", "Hatchback", 6, 5),
    ("Maruti", "Brezza", "SUV", 8, 5),
    ("Maruti", "Ertiga", "MPV", 9, 7),
    ("Mahindra", "XUV700", "SUV", 14, 7),
    ("Mahindra", "Scorpio", "SUV", 13, 7),
    ("Toyota", "Innova", "MPV", 18, 7),
    ("Honda", "City", "Sedan", 12, 5),
]
FUELS = ["Petrol", "Diesel", "CNG", "Electric"]
GEARS = ["Manual", "Automatic"]
COLORS = ["White", "Black", "Red", "Silver", "Blue", "Grey"]

conn = sqlite3.connect("vehicles.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS vehicles")
cur.execute("""
CREATE TABLE vehicles (
    id INTEGER PRIMARY KEY,
    brand TEXT,
    model TEXT,
    body_type TEXT,
    fuel TEXT,
    transmission TEXT,
    color TEXT,
    seats INTEGER,
    price_lakh REAL,
    year INTEGER,
    days_in_stock INTEGER,
    in_stock INTEGER
)
""")

rows = []
for _ in range(300):
    brand, model, body, base, seats = random.choice(MODELS)
    fuel = random.choice(FUELS)
    gear = random.choice(GEARS)
    price = base + random.uniform(0, 4)
    if gear == "Automatic":
        price += 1
    if fuel == "Electric":
        price += 5
    rows.append((
        brand, model, body, fuel, gear,
        random.choice(COLORS), seats, round(price, 2),
        random.choice([2023, 2024, 2025]),
        random.randint(1, 180),
        random.choice([1, 1, 1, 0]),   # about 75% in stock
    ))

cur.executemany(
    """INSERT INTO vehicles
       (brand, model, body_type, fuel, transmission, color, seats,
        price_lakh, year, days_in_stock, in_stock)
       VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
    rows,
)
conn.commit()

print("Sample rows:")
for row in cur.execute(
    "SELECT brand, model, fuel, transmission, price_lakh FROM vehicles LIMIT 5"
):
    print(row)
print("Rows:", cur.execute("SELECT COUNT(*) FROM vehicles").fetchone()[0])
conn.close()