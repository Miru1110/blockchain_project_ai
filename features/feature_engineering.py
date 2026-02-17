import pandas as pd
import numpy as np


def generate_features(df):

    # --------------------------------------------------
    # 1️⃣ STANDARDIZE COLUMN NAMES (for dataset support)
    # --------------------------------------------------

    # If external dataset format
    if "From" in df.columns:
        df = df.rename(columns={
            "From": "sender",
            "To": "receiver",
            "Value": "amount"
        })

    # --------------------------------------------------
    # 2️⃣ ENSURE REQUIRED COLUMNS EXIST
    # --------------------------------------------------

    required_cols = ["sender", "receiver", "amount"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Convert amount safely
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)

    # --------------------------------------------------
    # 3️⃣ YOUR ORIGINAL FEATURES (UNCHANGED LOGIC)
    # --------------------------------------------------

    # Transaction count per sender
    sender_counts = df.groupby("sender")["amount"].transform("count")
    df["sender_tx_count"] = sender_counts

    # Total amount sent per sender
    sender_total = df.groupby("sender")["amount"].transform("sum")
    df["sender_total_sent"] = sender_total

    # Average transaction value per sender
    sender_avg = df.groupby("sender")["amount"].transform("mean")
    df["sender_avg_amount"] = sender_avg

    # --------------------------------------------------
    # 4️⃣ FINAL FEATURE SET
    # --------------------------------------------------

    feature_df = df[[
        "amount",
        "sender_tx_count",
        "sender_total_sent",
        "sender_avg_amount"
    ]]

    return feature_df
