import joblib
import os


def get_feature_importance():

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_path = os.path.join(BASE_DIR, "ai_engine", "model.pkl")

    model = joblib.load(model_path)

    if not hasattr(model, "feature_importances_"):
        return []

    features = [
        "amount",
        "sender_tx_count",
        "sender_total_sent",
        "sender_avg_amount"
    ]

    results = []

    for f, i in zip(features, model.feature_importances_):
        results.append({
            "feature": f,
            "importance": round(float(i), 4)
        })

    results.sort(key=lambda x: x["importance"], reverse=True)

    return results
