import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

def simulate(n=1000):
    start = datetime.now() - timedelta(hours=24)
    rows = []
    for i in range(n):
        ts = start + timedelta(minutes=int(np.random.exponential(scale=10)))
        amount = np.round(np.random.lognormal(mean=3, sigma=1), 2)  # skewed
        device_change = np.random.choice([0,1], p=[0.9,0.1])
        ip_risk = np.random.choice([0,1], p=[0.85,0.15])
        hour = ts.hour
        country_mismatch = np.random.choice([0,1], p=[0.92,0.08])
        merchant_score = np.round(np.random.uniform(0,1), 3)
        # synthetic label: heuristic mix (for demo; not real-world)
        fraud = int((amount>3000) or (ip_risk and device_change) or (country_mismatch and merchant_score<0.2))
        rows.append([ts.isoformat(), amount, device_change, ip_risk, hour, country_mismatch, merchant_score, fraud])
    return pd.DataFrame(rows, columns=["timestamp","amount","device_change","ip_risk","hour","country_mismatch","merchant_score","fraud"])

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = simulate(1200)
    df.to_csv("data/synthetic_tx.csv", index=False)
    print("Saved data/synthetic_tx.csv", len(df))
