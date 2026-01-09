from fastapi.testclient import TestClient
from apps.api.main import app

def test_health():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_score():
    client = TestClient(app)
    payload = {"amount": 120.0, "device_change": 0, "ip_risk": 0, "hour": 12, "country_mismatch": 0, "merchant_score": 0.8}
    r = client.post("/score", json=payload)
    assert r.status_code == 200
    data = r.json()["result"]
    assert "risk_score" in data and "decision" in data
