"""Minimal FastAPI quote service for payouts fees."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.fees import compute_fee

app = FastAPI(title="Pravah Payouts API")


class FeeQuoteResponse(BaseModel):
    amount_paise: int
    mdr_paise: int
    gst_paise: int
    total_fee_paise: int
    net_payout_paise: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/fees/quote", response_model=FeeQuoteResponse)
def fee_quote(amount_paise: int, method: str) -> FeeQuoteResponse:
    try:
        breakdown = compute_fee(amount_paise, method)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return FeeQuoteResponse(
        amount_paise=breakdown.amount_paise,
        mdr_paise=breakdown.mdr_paise,
        gst_paise=breakdown.gst_paise,
        total_fee_paise=breakdown.total_fee_paise,
        net_payout_paise=breakdown.net_payout_paise,
    )
