# fraud-detetion
Lightweight fraud scoring for transactions with an API and simple web UI.

Features
Logistic regression trained on synthetic transactions
Single and batch scoring endpoints
Minimal UI (HTML + JS) to demo scoring live
Quick start
pip install -r requirements.txt
python apps/cli/simulate_tx.py
python apps/cli/score_tx.py
python -m uvicorn apps.api.main:app --host 0.0.0.0 --port 8000
python -m http.server 5500 -d web (open http://localhost:5500)
API
GET /health
POST /score
GET /batch?k=20
