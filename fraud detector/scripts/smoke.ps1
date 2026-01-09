Invoke-WebRequest -Uri "http://localhost:8000/health" -Method GET | Select-Object -ExpandProperty Content
Invoke-WebRequest -Uri "http://localhost:8000/batch?k=5" -Method GET | Select-Object -ExpandProperty Content
Invoke-WebRequest -Uri "http://localhost:8000/score" -Method POST -ContentType "application/json" -Body '{"amount":4500,"device_change":1,"ip_risk":1,"hour":2,"country_mismatch":1,"merchant_score":0.1}' | Select-Object -ExpandProperty Content
