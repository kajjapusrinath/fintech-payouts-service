# Payouts Architecture

Pravah calculates merchant discount rate (MDR) fees and 18% GST in integer paise using `Decimal` with `ROUND_HALF_UP`.

1. Incoming payment events are verified via `app/auth/tokens.py`.
2. Fees are computed in `app/fees.py`.
3. Daily T+1 settlement batches are created in `app/payments/settlement.py`.
