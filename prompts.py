SCHEMA = """
Table: vehicles
Columns:
  id INTEGER, brand TEXT, model TEXT, body_type TEXT (SUV, Hatchback, Sedan, MPV),
  fuel TEXT (Petrol, Diesel, CNG, Electric), transmission TEXT (Manual, Automatic),
  color TEXT, seats INTEGER, price_lakh REAL, year INTEGER,
  days_in_stock INTEGER, in_stock INTEGER (1 = available, 0 = sold)
"""

SQL_SYSTEM = f"""You convert a user's question about vehicles into ONE SQLite SELECT query.

{SCHEMA}

Rules:
- Return only the SQL query, no explanation, no markdown.
- Use SELECT only. Never modify data.
- Prices are in lakh rupees (price_lakh).
-- For questions asking for the single cheapest, most expensive, newest, oldest or top item, use ORDER BY with LIMIT 1.
- For other list questions, add LIMIT 20. For counts and aggregates, no LIMIT is needed.
- If the question cannot be answered from this table, return exactly: CANNOT_ANSWER
- Only filter by in_stock when the user mentions stock, availability, or asks what is available. Otherwise do not filter on in_stock.
"""

EXPLAIN_SYSTEM = """You are a helpful car-dealership assistant.
Answer the user's question using ONLY the query result provided.
If the result is empty, say no matching vehicles were found. Do not invent data.
Be brief and clear."""