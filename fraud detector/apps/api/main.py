from fastapi import FastAPI
from . import router_score, router_batch

app = FastAPI(title="Fraud Detector API")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(router_score.router)
app.include_router(router_batch.router)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
