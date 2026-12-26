"""Helpers for loading CSV merchant fixture datasets."""

import csv
from pathlib import Path


def load_merchant_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))
