from fastapi import APIRouter
import pandas as pd
from apps.cli.score_tx import score_one

router = APIRouter()

@router.get("/batch")
def batch(k: int = 20):
    df = pd.read_csv("data/synthetic_tx.csv").tail(k)
    outputs = []
    for _, r in df.iterrows():
        payload = {
            "amount": float(r["amount"]),
            "device_change": int(r["device_change"]),
            "ip_risk": int(r["ip_risk"]),
            "hour": int(r["hour"]),
            "country_mismatch": int(r["country_mismatch"]),
            "merchant_score": float(r["merchant_score"]),
        }
        outputs.append({"payload": payload, "result": score_one(payload)})
    return {"count": len(outputs), "items": outputs}
