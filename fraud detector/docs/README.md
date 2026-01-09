# Fraud Detector MVP

Lightweight fraud scoring for transactions with an API and simple web UI.

## Features
- Logistic regression trained on synthetic transactions
- Single and batch scoring endpoints
- Minimal UI (HTML + JS) to demo scoring live

## Quick start
1. pip install -r requirements.txt
2. python apps/cli/simulate_tx.py
3. python apps/cli/score_tx.py
4. python -m uvicorn apps.api.main:app --host 0.0.0.0 --port 8000
5. python -m http.server 5500 -d web (open http://localhost:5500)

## API
- GET /health
- POST /score
- GET /batch?k=20
