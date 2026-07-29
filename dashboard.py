import streamlit as st
import json

st.title("Transaction Alert Dashboard")
st.write("Live view of processed transaction alerts")

try:
    with open("alert_log.json") as f:
        alerts = json.load(f)

    for entry in alerts:
        txn = entry["transaction"]
        st.subheader(f"{txn['account_id']} — ${txn['amount']} ({txn['type']})")
        st.text(entry["analysis"])
        st.divider()
except FileNotFoundError:
    st.write("No alerts yet — run producer.py and consumer.py first.")