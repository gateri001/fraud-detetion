from fastapi.testclient import TestClient
from apps.api.main import app

def test_batch_endpoint():
    client = TestClient(app)
    r = client.get("/batch?k=5")
    assert r.status_code == 200
    data = r.json()
    assert "items" in data and data["count"] == len(data["items"])

