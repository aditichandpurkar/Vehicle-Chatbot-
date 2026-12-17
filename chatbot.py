import re
import sqlite3
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SQL_SYSTEM, EXPLAIN_SYSTEM
load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

BLOCKED = ["insert", "update", "delete", "drop", "alter", "create", "attach", "pragma", "replace"]


def ask_llm(system, user):
    response = client.models.generate_content(
        model=MODEL,
        contents=user,
        config=types.GenerateContentConfig(system_instruction=system, temperature=0),
    )
    return response.text.strip()


def clean_sql(text):
    return re.sub(r"^```(?:sql)?|```$", "", text.strip(), flags=re.MULTILINE).strip()


def is_safe(sql):
    s = sql.strip().rstrip(";").lower()
    if not s.startswith("select"):
        return False
    if ";" in s:
        return False
    words = re.findall(r"[a-z_]+", s)
    return not any(b in words for b in BLOCKED)


def run_query(sql):
    conn = sqlite3.connect("file:vehicles.db?mode=ro", uri=True)
    cur = conn.execute(sql)
    cols = [c[0] for c in cur.description]
    rows = cur.fetchall()
    conn.close()
    return cols, rows


def answer(question):
    sql = clean_sql(ask_llm(SQL_SYSTEM, question))

    if sql == "CANNOT_ANSWER":
        return "I can only answer questions about the vehicle stock.", sql
    if not is_safe(sql):
        return "Sorry, I can't run that request.", sql

    try:
        cols, rows = run_query(sql)
    except sqlite3.Error as e:
        return f"That query didn't work: {e}", sql

    result = f"Columns: {cols}\nRows: {rows[:20]}"
    reply = ask_llm(EXPLAIN_SYSTEM, f"Question: {question}\n\nQuery result:\n{result}")
    return reply, sql


if __name__ == "__main__":
    while True:
        question = input("\nAsk about vehicles (type 'quit' to stop): ")
        if question.lower() == "quit":
            break
        reply, sql = answer(question)
        print("SQL:", sql)
        print("Answer:", reply)