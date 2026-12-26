"""Merchant lookup utilities."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Merchant:
    merchant_id: str
    name: str
    city: str
    status: str = "active"


def filter_merchants(
    merchants: list[Merchant], *, city: str | None = None, status: str = "active"
) -> list[Merchant]:
    """Return merchants matching status and optional city filter, sorted by name."""
    results = [
        m
        for m in merchants
        if m.status == status and (city is None or m.city.lower() == city.lower())
    ]
    return sorted(results, key=lambda m: m.name)
