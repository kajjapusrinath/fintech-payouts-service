from app.merchants import Merchant, filter_merchants, search_merchants_by_name

SAMPLE = [
    Merchant("m1", "Kaveri Kirana", "Bengaluru", "active"),
    Merchant("m2", "Spice Kitchen", "Mumbai", "active"),
    Merchant("m3", "Annapurna Mart", "Bengaluru", "paused"),
    Merchant("m4", "Bakers Hub", "Bengaluru", "active"),
]


def test_filter_merchants_by_city_sorted() -> None:
    res = filter_merchants(SAMPLE, city="bengaluru")
    assert [m.merchant_id for m in res] == ["m4", "m1"]


def test_filter_merchants_paused_status() -> None:
    res = filter_merchants(SAMPLE, status="paused")
    assert [m.merchant_id for m in res] == ["m3"]


def test_search_merchants_by_name() -> None:
    res = search_merchants_by_name(SAMPLE, "kirana")
    assert [m.merchant_id for m in res] == ["m1"]
    assert search_merchants_by_name(SAMPLE, "   ") == []
