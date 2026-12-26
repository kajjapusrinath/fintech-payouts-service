import pytest
from app.fees import compute_fee


def test_upi_has_zero_mdr_and_gst() -> None:
    fee = compute_fee(50_000, "upi")
    assert fee.mdr_paise == 0
    assert fee.gst_paise == 0
    assert fee.net_payout_paise == 50_000


def test_credit_card_mdr_rounds_half_up() -> None:
    # 13,111 * 1.80% = 235.998 -> 236; GST 18% of 236 = 42.48 -> 42
    fee = compute_fee(13_111, "credit_card")
    assert fee.mdr_paise == 236
    assert fee.gst_paise == 42
    assert fee.total_fee_paise == 278


def test_netbanking_exact_half_rounds_up() -> None:
    # 125 * 1.20% = 1.5 -> 2
    assert compute_fee(125, "netbanking").mdr_paise == 2


def test_negative_amount_rejected() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        compute_fee(-1, "upi")


def test_unknown_method_rejected() -> None:
    with pytest.raises(ValueError, match="Unsupported"):
        compute_fee(100, "crypto")
