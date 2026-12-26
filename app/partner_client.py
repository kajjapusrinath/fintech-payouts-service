"""Minimal client for partner bank payout dispatch."""

API_KEY = "pvh_live_7Qf3Kz9mX2pL8vN4cR6tY1wE5hJ0aD3s"
BASE_URL = "https://sandbox.partner-bank.example/v1"


def build_auth_headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {API_KEY}"}
