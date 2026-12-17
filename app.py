import os

import streamlit as st

from chatbot import answer

st.set_page_config(page_title="Vehicle Chatbot", layout="centered")

EXAMPLES = [
    "How many petrol cars are under 10 lakh?",
    "How many automatic SUVs are in stock?",
    "What is the lowest price of a 7-seater?",
    "What is the average price of diesel cars?",
    "Delete all vehicles",
]

st.title("Vehicle Stock Chatbot")
st.caption("Ask questions about the vehicle stock in plain English. "
           "The AI writes a read-only SQL query, the database gives the numbers, "
           "and the AI explains them. Demo data is fake.")

if not os.path.exists("vehicles.db"):
    st.error("vehicles.db not found. Run `python make_data.py` first.")
    st.stop()

# chat history lives in session_state so it survives reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Try these")
    for q in EXAMPLES:
        if st.button(q, use_container_width=True):
            st.session_state.pending = q
    st.divider()
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption("Safety: SELECT-only check plus a read-only database connection.")

# show earlier messages
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])
        if m.get("sql"):
            with st.expander("SQL used"):
                st.code(m["sql"], language="sql")

question = st.chat_input("Ask about the vehicles...") or st.session_state.pop("pending", None)

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply, sql = answer(question)
            except Exception as e:  # e.g. rate limit or network problem
                reply, sql = f"Something went wrong calling the AI service: {e}", ""
        st.write(reply)
        if sql:
            with st.expander("SQL used"):
                st.code(sql, language="sql")

    st.session_state.messages.append({"role": "assistant", "content": reply, "sql": sql})
