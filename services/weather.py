"""Wetter-Service (Open-Meteo).

Aufbau in drei Schichten:
1. ``_fetch_payload``  – holt rohe JSON-Daten (Netzwerk, gecached)
2. ``parse_report``    – wandelt JSON in typisierte Objekte (reine Funktion, testbar)
3. ``get_weather``     – öffentliche Funktion für die UI, fängt Fehler ab
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date

import requests
import streamlit as st

import config

logger = logging.getLogger(__name__)

API_URL = "https://api.open-meteo.com/v1/forecast"

# WMO-Wettercodes -> (Beschreibung, Icon)
WEATHER_CODES: dict[int, tuple[str, str]] = {
    0: ("Klar", "☀️"),
    1: ("Überwiegend klar", "🌤️"),
    2: ("Teilweise bewölkt", "⛅"),
    3: ("Bedeckt", "☁️"),
    45: ("Nebel", "🌫️"),
    48: ("Reifnebel", "🌫️"),
    51: ("Leichter Nieselregen", "🌦️"),
    53: ("Nieselregen", "🌦️"),
    55: ("Starker Nieselregen", "🌧️"),
    56: ("Gefrierender Nieselregen", "🌧️"),
    57: ("Starker gefrierender Nieselregen", "🌧️"),
    61: ("Leichter Regen", "🌦️"),
    63: ("Regen", "🌧️"),
    65: ("Starker Regen", "🌧️"),
    66: ("Gefrierender Regen", "🌧️"),
    67: ("Starker gefrierender Regen", "🌧️"),
    71: ("Leichter Schneefall", "🌨️"),
    73: ("Schneefall", "🌨️"),
    75: ("Starker Schneefall", "❄️"),
    77: ("Schneegriesel", "❄️"),
    80: ("Leichte Regenschauer", "🌦️"),
    81: ("Regenschauer", "🌧️"),
    82: ("Heftige Regenschauer", "⛈️"),
    85: ("Leichte Schneeschauer", "🌨️"),
    86: ("Schneeschauer", "❄️"),
    95: ("Gewitter", "⛈️"),
    96: ("Gewitter mit Hagel", "⛈️"),
    99: ("Gewitter mit starkem Hagel", "⛈️"),
}


def describe(code: int) -> tuple[str, str]:
    """Liefert (Beschreibung, Icon) zu einem WMO-Code."""
    return WEATHER_CODES.get(code, ("Unbekannt", "❔"))


@dataclass(frozen=True)
class CurrentWeather:
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    code: int

    @property
    def description(self) -> str:
        return describe(self.code)[0]

    @property
    def icon(self) -> str:
        return describe(self.code)[1]


@dataclass(frozen=True)
class DailyForecast:
    day: date
    temp_max: float
    temp_min: float
    rain_probability: int
    code: int

    @property
    def description(self) -> str:
        return describe(self.code)[0]

    @property
    def icon(self) -> str:
        return describe(self.code)[1]


@dataclass(frozen=True)
class WeatherReport:
    current: CurrentWeather
    daily: list[DailyForecast]


def parse_report(payload: dict) -> WeatherReport:
    """Wandelt die Open-Meteo-Antwort in typisierte Objekte um.

    Wirft KeyError/ValueError bei unerwartetem Format – der Aufrufer
    entscheidet, wie damit umgegangen wird.
    """
    cur = payload["current"]
    current = CurrentWeather(
        temperature=float(cur["temperature_2m"]),
        feels_like=float(cur["apparent_temperature"]),
        humidity=int(cur["relative_humidity_2m"]),
        wind_speed=float(cur["wind_speed_10m"]),
        code=int(cur["weather_code"]),
    )

    d = payload["daily"]
    daily = [
        DailyForecast(
            day=date.fromisoformat(d["time"][i]),
            temp_max=float(d["temperature_2m_max"][i]),
            temp_min=float(d["temperature_2m_min"][i]),
            rain_probability=int(d["precipitation_probability_max"][i] or 0),
            code=int(d["weather_code"][i]),
        )
        for i in range(len(d["time"]))
    ]
    return WeatherReport(current=current, daily=daily)


@st.cache_data(ttl=config.CACHE_TTL_SECONDS, show_spinner=False)
def _fetch_payload() -> dict:
    """Holt Rohdaten. Fehler werden bewusst NICHT abgefangen:
    Streamlit cached keine Exceptions – so bleibt ein kurzer Netzwerkfehler
    nicht 30 Minuten im Cache hängen."""
    response = requests.get(
        API_URL,
        params={
            "latitude": config.LATITUDE,
            "longitude": config.LONGITUDE,
            "current": (
                "temperature_2m,apparent_temperature,relative_humidity_2m,"
                "wind_speed_10m,weather_code"
            ),
            "daily": (
                "weather_code,temperature_2m_max,temperature_2m_min,"
                "precipitation_probability_max"
            ),
            "forecast_days": config.FORECAST_DAYS,
            "timezone": config.TIMEZONE,
        },
        timeout=config.REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


def get_weather() -> WeatherReport | None:
    """Öffentliche Schnittstelle: Wetterbericht oder None bei Fehler."""
    try:
        return parse_report(_fetch_payload())
    except (requests.RequestException, KeyError, ValueError, IndexError):
        logger.exception("Wetterdaten konnten nicht geladen werden")
        return None
