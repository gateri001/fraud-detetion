const API = "http://localhost:8000";

async function score() {
  const payload = {
    amount: parseFloat(document.getElementById("amount").value),
    device_change: parseInt(document.getElementById("device_change").value),
    ip_risk: parseInt(document.getElementById("ip_risk").value),
    hour: parseInt(document.getElementById("hour").value),
    country_mismatch: parseInt(document.getElementById("country_mismatch").value),
    merchant_score: parseFloat(document.getElementById("merchant_score").value),
  };
  const res = await fetch(`${API}/score`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await res.json();
  document.getElementById("single_out").textContent = JSON.stringify(data, null, 2);
}

async function batch() {
  const k = parseInt(document.getElementById("k").value);
  const res = await fetch(`${API}/batch?k=${k}`);
  const data = await res.json();
  document.getElementById("batch_out").textContent = JSON.stringify(data, null, 2);
}
