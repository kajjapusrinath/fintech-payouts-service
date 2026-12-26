"""Fee calculation using exact Decimal ROUND_HALF_UP integer-paise math."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

MDR_RATES: dict[str, Decimal] = {
    "upi": Decimal("0.0000"),
    "debit_card": Decimal("0.0090"),
    "netbanking": Decimal("0.0120"),
    "credit_card": Decimal("0.0180"),
}

GST_RATE = Decimal("0.18")


@dataclass(frozen=True)
class FeeBreakdown:
    amount_paise: int
    mdr_paise: int
    gst_paise: int

    @property
    def total_fee_paise(self) -> int:
        return self.mdr_paise + self.gst_paise

    @property
    def net_payout_paise(self) -> int:
        return self.amount_paise - self.total_fee_paise


def _round_half_up(value: Decimal) -> int:
    return int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def compute_fee(amount_paise: int, method: str) -> FeeBreakdown:
    """Compute MDR and GST fee breakdown for a payment amount in paise."""
    if amount_paise < 0:
        raise ValueError("amount_paise must be non-negative")
    if method not in MDR_RATES:
        raise ValueError(f"Unsupported payment method: {method}")

    mdr = _round_half_up(Decimal(amount_paise) * MDR_RATES[method])
    gst = _round_half_up(Decimal(mdr) * GST_RATE)
    return FeeBreakdown(amount_paise=amount_paise, mdr_paise=mdr, gst_paise=gst)
