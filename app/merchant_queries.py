"""SQL helpers for merchant reporting."""


def build_merchant_query(city: str, status: str) -> str:
    return (
        "SELECT merchant_id, name, city, status FROM merchants "
        f"WHERE city = '{city}' AND status = '{status}' ORDER BY name"
    )
