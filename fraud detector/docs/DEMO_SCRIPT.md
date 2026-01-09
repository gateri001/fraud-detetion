# Demo Script (2 minutes)

1) Generate & train
- python apps/cli/simulate_tx.py
- python apps/cli/score_tx.py

2) Start API
- python -m uvicorn apps.api.main:app --host 0.0.0.0 --port 8000

3) UI
- python -m http.server 5500 -d web
- Open http://localhost:5500 and score a transaction (set high amount, set risks to 1)

4) PowerShell checks
- Invoke-WebRequest "http://localhost:8000/health"
- Invoke-WebRequest "http://localhost:8000/batch?k=5"
- Invoke-WebRequest -Uri "http://localhost:8000/score" -Method POST -ContentType "application/json" -Body '{"amount":4500,"device_change":1,"ip_risk":1,"hour":2,"country_mismatch":1,"merchant_score":0.1}'
