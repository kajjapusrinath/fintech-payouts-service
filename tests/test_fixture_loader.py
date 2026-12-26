from pathlib import Path

from app.fixture_loader import load_merchant_rows


def test_load_merchant_rows() -> None:
    rows = load_merchant_rows(Path("tests/fixtures/sample_merchants.csv"))
    assert len(rows) == 430
