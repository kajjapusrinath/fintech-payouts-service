from app.payout_split import split_payout


def test_split_payout_even() -> None:
    assert split_payout(1000, 4) == [250, 250, 250, 250]
