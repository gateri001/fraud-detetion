from fastapi import APIRouter
from pydantic import BaseModel, Field
from apps.cli.score_tx import score_one

class TxPayload(BaseModel):
    amount: float = Field(..., ge=0)
    device_change: int = Field(..., ge=0, le=1)
    ip_risk: int = Field(..., ge=0, le=1)
    hour: int = Field(..., ge=0, le=23)
    country_mismatch: int = Field(..., ge=0, le=1)
    merchant_score: float = Field(..., ge=0.0, le=1.0)

router = APIRouter()

@router.post("/score")
def score_tx(payload: TxPayload):
    result = score_one(payload.model_dump())
    return {"input": payload.model_dump(), "result": result}
