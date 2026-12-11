"""FraudGate — transaction risk scoring API."""
import os

from fastapi import FastAPI
from pydantic import BaseModel, Field

BUILD_SHA = os.environ.get("BUILD_SHA", "unknown")
DECISION_THRESHOLD = float(os.environ.get("DECISION_THRESHOLD", "0.55"))

app = FastAPI(title="FraudGate", version="1.0")

HIGH_RISK_COUNTRIES = {"XA", "XB", "XC"}


class Transaction(BaseModel):
    amount: float = Field(..., ge=0)
    country: str
    card_age_days: int = Field(..., ge=0)
    prior_disputes: int = Field(..., ge=0)
    is_night: int = Field(..., ge=0, le=1)


@app.get("/health")
def health():
    return {"status": "ok", "build_sha": BUILD_SHA}


@app.get("/version")
def version():
    return {"build_sha": BUILD_SHA, "threshold": DECISION_THRESHOLD}


@app.post("/score")
def score(txn: Transaction):
    risk = 0.0
    risk += min(txn.amount / 5000.0, 0.45)
    risk += 0.25 if txn.country in HIGH_RISK_COUNTRIES else 0.0
    risk += 0.20 if txn.card_age_days < 30 else 0.0
    risk += min(txn.prior_disputes * 0.12, 0.30)
    risk += 0.10 if txn.is_night else 0.0
    risk = round(min(risk, 1.0), 4)

    return {
        "risk_score": risk,
        "decision": "review" if risk >= DECISION_THRESHOLD else "approve",
        "build_sha": BUILD_SHA,
    }
