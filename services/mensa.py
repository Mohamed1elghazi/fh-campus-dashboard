"""Mensa-Steinfurt-Datenquelle."""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date

import requests
import streamlit as st

import config

logger = logging.getLogger(__name__)

API_URL = "https://mensa-st.bburke.de/app/api.php"


@dataclass(frozen=True)
class Meal:
    id: int
    name: str
    category: str
    student_price: float
    employee_price: float | None
    notes: tuple[str, ...]

    @property
    def is_vegan(self) -> bool:
        return any("vegan" in note.lower() for note in self.notes)

    @property
    def is_vegetarian(self) -> bool:
        return any("vegetarisch" in note.lower() for note in self.notes)

    @property
    def contains_pork(self) -> bool:
        return any("schwein" in note.lower() for note in self.notes)

    @property
    def contains_alcohol(self) -> bool:
        return any("alkohol" in note.lower() for note in self.notes)


@dataclass(frozen=True)
class MensaMenu:
    day: date
    meals: list[Meal]


def parse_menu(payload: dict) -> MensaMenu:
    """Wandelt die API-Antwort in typisierte Menüdaten um."""
    meals = [
        Meal(
            id=int(item["id"]),
            name=str(item["name"]).strip(),
            category=str(item["category"]).strip(),
            student_price=float(item["prices"]["students"]),
            employee_price=(
                float(item["prices"]["employees"])
                if item["prices"].get("employees") is not None
                else None
            ),
            notes=tuple(str(note).strip() for note in item.get("notes", [])),
        )
        for item in payload["meals"]
    ]
    return MensaMenu(day=date.fromisoformat(payload["date"]), meals=meals)


@st.cache_data(ttl=config.CACHE_TTL_SECONDS, show_spinner=False)
def _fetch_payload(menu_day: str) -> dict:
    response = requests.get(
        API_URL,
        params={"date": menu_day},
        timeout=config.REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


def get_menu(menu_day: date) -> MensaMenu | None:
    """Liefert den Speiseplan oder None bei einem Netzwerk- oder Formatfehler."""
    try:
        return parse_menu(_fetch_payload(menu_day.isoformat()))
    except (requests.RequestException, KeyError, TypeError, ValueError, IndexError):
        logger.exception("Mensa-Daten für %s konnten nicht geladen werden", menu_day)
        return None
