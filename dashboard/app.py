import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import time

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="Fraud Monitoring System", layout="wide")

st.title("🔐 Blockchain Fraud Monitoring System")

# ----------------------------
# ROLE SELECTION
# ----------------------------
role = st.sidebar.radio("Login As", ["Admin", "User"])

st.sidebar.markdown("---")
auto_refresh = st.sidebar.checkbox("Auto Refresh (Live Mode)")

if auto_refresh:
    time.sleep(5)
    st.rerun()

# ======================================================
# ADMIN PANEL
# ======================================================
if role == "Admin":

    st.header("Admin Dashboard")

    # 1️⃣ System Stats
    stats = requests.get(f"{API_BASE}/stats").json()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Transactions", stats["total_transactions"])
    col2.metric("ML Scored", stats["total_ml_scores"])
    col3.metric("Historic Records", stats["total_historic_records"])

    st.markdown("---")

    # 2️⃣ All Transactions
    st.subheader("All Transactions")
    txs = requests.get(f"{API_BASE}/transactions").json()
    st.dataframe(pd.DataFrame(txs))

    # 3️⃣ Alerts
    st.subheader("Fraud Alerts")
    alerts = requests.get(f"{API_BASE}/alerts").json()
    st.dataframe(pd.DataFrame(alerts))

    st.markdown("---")

    # 4️⃣ Graph Analytics
    st.subheader("Top Central Wallets")
    top_wallets = requests.get(f"{API_BASE}/top-wallets").json()
    df_top = pd.DataFrame(top_wallets)
    st.dataframe(df_top)

    if not df_top.empty:
        fig, ax = plt.subplots()
        ax.bar(df_top["wallet"], df_top["degree"])
        ax.set_xticklabels(df_top["wallet"], rotation=45)
        st.pyplot(fig)

    # 5️⃣ XAI
    st.subheader("Model Explainability")
    insights = requests.get(f"{API_BASE}/model-insights").json()
    df_insight = pd.DataFrame(insights)
    st.dataframe(df_insight)

    if not df_insight.empty:
        fig, ax = plt.subplots()
        ax.barh(df_insight["feature"], df_insight["importance"])
        st.pyplot(fig)


# ======================================================
# USER PANEL
# ======================================================
else:

    st.header("User Wallet View")

    address = st.text_input("Enter Your Wallet Address")

    if address:

        wallet_data = requests.get(f"{API_BASE}/wallet/{address}").json()

        st.subheader("Your Risk Score Records")
        st.dataframe(pd.DataFrame(wallet_data["risk_scores"]))

        st.subheader("Your Alerts")
        user_alerts = requests.get(f"{API_BASE}/user-alerts/{address}").json()
        st.dataframe(pd.DataFrame(user_alerts))
