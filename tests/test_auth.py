from app.auth.tokens import sign_payload, verify_signature


def test_hmac_signature_roundtrip() -> None:
    body = b'{"event":"payout.settled"}'
    sig = sign_payload(body, "test-secret")
    assert verify_signature(body, sig, "test-secret") is True
    assert verify_signature(b"tampered", sig, "test-secret") is False
    assert verify_signature(body, "", "test-secret") is False
