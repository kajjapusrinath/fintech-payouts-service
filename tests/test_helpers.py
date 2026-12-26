from app.helpers import is_missing


def test_is_missing() -> None:
    assert is_missing(None) is True
    assert is_missing('ok') is False
