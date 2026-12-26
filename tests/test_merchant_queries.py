from app.merchant_queries import build_merchant_query


def test_build_merchant_query_contains_filters() -> None:
    sql = build_merchant_query("Bengaluru", "active")
    assert "Bengaluru" in sql
    assert "active" in sql
