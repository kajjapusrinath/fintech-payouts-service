from app.payments.settlement import PayoutLine, build_settlement_batch


def test_settlement_batch_aggregates_per_merchant() -> None:
    batch = build_settlement_batch(
        [
            PayoutLine("m1", 10_000, "upi"),
            PayoutLine("m1", 13_111, "credit_card"),
            PayoutLine("m2", 1_000, "debit_card"),
        ]
    )
    assert set(batch.keys()) == {"m1", "m2"}
    assert batch["m1"].transaction_count == 2
    assert batch["m1"].gross_paise == 23_111
    assert batch["m1"].total_fees_paise == 278
    assert batch["m1"].net_payout_paise == 22_833
    assert batch["m2"].gross_paise == 1_000


def test_settlement_batch_empty() -> None:
    assert build_settlement_batch([]) == {}
