import os
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from features.feature_engineering import generate_features

# Load historic dataset
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, "..", "external_data", "datasets", "Eth_Txs.csv")

df = pd.read_csv(data_path)

# -------------------------------------------------
# Ensure label column exists (Auto-generate if not)
# -------------------------------------------------
if "label" not in df.columns:

    # Convert numeric fields safely
    df["Value"] = pd.to_numeric(df["Value"], errors="coerce")
    df["[TxFee]"] = pd.to_numeric(df["[TxFee]"], errors="coerce")

    # Fill missing numeric values with median
    df["Value"].fillna(df["Value"].median(), inplace=True)
    df["[TxFee]"].fillna(df["[TxFee]"].median(), inplace=True)

    # Fraud rule:
    # Mark top 5% highest Value OR TxFee as fraud
    value_threshold = df["Value"].quantile(0.95)
    fee_threshold = df["[TxFee]"].quantile(0.95)

    df["label"] = (
        (df["Value"] > value_threshold) |
        (df["[TxFee]"] > fee_threshold)
    ).astype(int)

# Generate feature matrix
X = generate_features(df)
y = df["label"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
print(classification_report(y_test, predictions))

# Save model
model_path = os.path.join(BASE_DIR, "model.pkl")
joblib.dump(model, model_path)

print("Model trained and saved successfully.")
