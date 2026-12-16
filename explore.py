import sqlite3

conn = sqlite3.connect("vehicles.db")
cur = conn.cursor()

print(cur.execute("SELECT COUNT(*) FROM vehicles WHERE fuel='Petrol' AND price_lakh < 10").fetchone())
print(cur.execute("SELECT COUNT(*) FROM vehicles WHERE body_type='SUV' AND transmission='Automatic' AND in_stock=1").fetchone())
print(cur.execute("SELECT brand, model, price_lakh FROM vehicles WHERE seats=7 ORDER BY price_lakh LIMIT 1").fetchone())