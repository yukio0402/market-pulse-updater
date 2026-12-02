"""Monthly BIS real effective exchange rate observations in market.csv."""

from calendar import monthrange
from datetime import date
from math import isfinite


REER_COLUMNS = ("REER_JP", "REER_US", "REER_GB", "REER_DE", "REER_CH", "REER_AU")


def month_end_reer(day: date, row: dict[str, str]) -> dict[str, str]:
    """Return original index values on the last calendar day of the month."""
    if day.day != monthrange(day.year, day.month)[1]:
        return {}
    observations = {}
    for column in REER_COLUMNS:
        raw = row.get(column)
        if raw is None or not raw.strip():
            continue
        try:
            value = float(raw)
        except ValueError:
            value = float("nan")
        if not isfinite(value) or value <= 0:
            raise ValueError(f"{column} has an invalid month-end index on {day}")
        observations[column] = raw
    return observations
