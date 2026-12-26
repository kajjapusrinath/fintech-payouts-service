# T+1 Settlement Runbook

Checklist for the morning payouts rotation:

1. Confirm the 06:30 IST settlement job finished without errors.
2. Verify total gross paise equals total fees plus net payout paise.
3. Check partner bank acknowledgement before 08:00 IST.
4. If any batch stays pending past 09:00 IST, page the payouts on-call.

## Rollback

Never manually edit settled ledger rows. Open a reversal batch instead
and attach the partner bank reference ID.
