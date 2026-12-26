"""Volume discount tiers for high-throughput merchants."""


def compute_discount_bps(monthly_volume_paise: int) -> int:
    if monthly_volume_paise < 0:
        raise ValueError("monthly_volume_paise must be non-negative")
    if monthly_volume_paise >= 100_000_000:
        return 25
    if monthly_volume_paise >= 25_000_000:
        return 15
    if monthly_volume_paise >= 5_000_000:
        return 5
    return 0
