from app.api import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_fee_quote() -> None:
    resp = client.get("/fees/quote", params={"amount_paise": 13111, "method": "credit_card"})
    assert resp.status_code == 200
    assert resp.json()["mdr_paise"] == 236
    assert resp.json()["gst_paise"] == 42


def test_fee_quote_bad_method() -> None:
    resp = client.get("/fees/quote", params={"amount_paise": 1000, "method": "invalid"})
    assert resp.status_code == 400
