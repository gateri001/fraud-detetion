import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

MODEL_PATH = "apps/api/_model.pkl"

def train_model(csv_path="data/synthetic_tx.csv"):
    df = pd.read_csv(csv_path)
    X = df[["amount","device_change","ip_risk","hour","country_mismatch","merchant_score"]]
    y = df["fraud"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=True, random_state=42)
    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)
    # simple pickle save
    import pickle, os
    os.makedirs("apps/api", exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    # quick metrics
    acc = model.score(X_test, y_test)
    print(f"Model trained. Accuracy={acc:.3f} saved at {MODEL_PATH}")

def score_one(payload):
    import pickle
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    x = np.array([[payload["amount"], payload["device_change"], payload["ip_risk"], payload["hour"], payload["country_mismatch"], payload["merchant_score"]]])
    prob = float(model.predict_proba(x)[0,1])
    decision = "challenge" if prob >= 0.5 else "allow"
    return {"risk_score": round(prob, 3), "decision": decision}

if __name__ == "__main__":
    train_model()
    sample = {"amount": 4500.0, "device_change": 1, "ip_risk": 1, "hour": 2, "country_mismatch": 1, "merchant_score": 0.1}
    print("Sample score:", score_one(sample))
