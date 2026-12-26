# Pravah Payouts Demo (Target Repository for Shipyard)

Small fictional merchant payouts service used as the public target repository for Shipyard's pilot checklist.

## Layout
- `app/fees.py` — MDR & GST fee calculation with `ROUND_HALF_UP` integer-paise arithmetic
- `app/merchants.py` — merchant directory helpers
- `app/api.py` — FastAPI fee quote endpoint
- `app/payments/settlement.py` — **protected path**: T+1 payout settlement batching
- `app/auth/tokens.py` — **protected path**: HMAC webhook signature verification
- `tests/` — pytest suite covering fees, merchants, settlement, auth, and API

## Running locally
```bash
pip install -r requirements.txt -r requirements-dev.txt
ruff check .
pytest -q
```
