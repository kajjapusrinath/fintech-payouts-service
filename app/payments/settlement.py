"""Protected path: T+1 payout batching logic."""

from __future__ import annotations

from dataclasses import dataclass

from app.fees import compute_fee


@dataclass(frozen=True)
class PayoutLine:
    merchant_id: str
    gross_paise: int
    method: str


@dataclass(frozen=True)
class SettlementSummary:
    merchant_id: str
    transaction_count: int
    gross_paise: int
    total_fees_paise: int
    net_payout_paise: int


def build_settlement_batch(lines: list[PayoutLine]) -> dict[str, SettlementSummary]:
    """Aggregate T+1 settlement totals per merchant."""
    if not lines:
        return {}
    totals: dict[str, list[int]] = {}
    for line in lines:
        fee = compute_fee(line.gross_paise, line.method)
        acc = totals.setdefault(line.merchant_id, [0, 0, 0, 0])
        acc[0] += 1
        acc[1] += line.gross_paise
        acc[2] += fee.total_fee_paise
        acc[3] += fee.net_payout_paise

    return {
        mid: SettlementSummary(
            merchant_id=mid,
            transaction_count=vals[0],
            gross_paise=vals[1],
            total_fees_paise=vals[2],
            net_payout_paise=vals[3],
        )
        for mid, vals in totals.items()
    }
