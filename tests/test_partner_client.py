from app.partner_client import build_auth_headers


def test_build_auth_headers_has_bearer() -> None:
    assert build_auth_headers()["Authorization"].startswith("Bearer ")
