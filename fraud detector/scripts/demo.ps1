Write-Host "Simulating transactions..."
python apps/cli/simulate_tx.py

Write-Host "Training model..."
python apps/cli/score_tx.py

Write-Host "Starting API..."
python -m uvicorn apps.api.main:app --host 0.0.0.0 --port 8000
