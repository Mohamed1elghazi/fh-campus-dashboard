"""Kleine Hilfsfunktionen ohne Streamlit-Abhängigkeit."""
from __future__ import annotations

from datetime import date, datetime
from zoneinfo import ZoneInfo

import config

WEEKDAYS_SHORT = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")


def now() -> datetime:
    """Aktuelle Zeit in der Zeitzone des Campus (unabhängig vom Server)."""
    return datetime.now(ZoneInfo(config.TIMEZONE))


def greeting(moment: datetime | None = None) -> str:
    """Tageszeitabhängige Begrüßung."""
    hour = (moment or now()).hour
    if 5 <= hour < 11:
        return "Guten Morgen"
    if 11 <= hour < 17:
        return "Guten Tag"
    if 17 <= hour < 22:
        return "Guten Abend"
    return "Gute Nacht"


def format_day(day: date) -> str:
    """z. B. 'Mo 14.12.'"""
    return f"{WEEKDAYS_SHORT[day.weekday()]} {day:%d.%m.}"
