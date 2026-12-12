"""Zentrale Konfiguration.

Alle festen Werte (Koordinaten, Links, Texte) liegen hier an EINER Stelle.
Wer eine URL ändern will, muss nur diese Datei anfassen.
"""
from __future__ import annotations

from dataclasses import dataclass

APP_NAME = "FH Campus Dashboard"
APP_VERSION = "3.0"

# --- Standort & Wetter -------------------------------------------------------
LOCATION_NAME = "Steinfurt"
LATITUDE = 52.15
LONGITUDE = 7.33
TIMEZONE = "Europe/Berlin"
FORECAST_DAYS = 5

# --- Netzwerk ----------------------------------------------------------------
CACHE_TTL_SECONDS = 1800  # Wetterdaten 30 Minuten zwischenspeichern
REQUEST_TIMEOUT = 10      # Sekunden


@dataclass(frozen=True)
class Link:
    """Ein externer Link mit Beschriftung, Icon und Kurzbeschreibung."""

    label: str
    url: str
    description: str = ""
    icon: str = "🔗"


# --- Externe Ressourcen ------------------------------------------------------
MENSA = Link("Mensa Steinfurt", "https://mensa-st.bburke.de/",
             "Speiseplan Steinfurt", "🍽️")
TRANSPORT = Link("Bus & Bahn Münsterland",
                 "https://www.bus-und-bahn-im-muensterland.de/",
                 "Verbindungen nach Münster", "🚆")
DEUTSCHE_BAHN = Link("Deutsche Bahn", "https://www.bahn.de/",
                     "Fernverkehr & Tickets", "🚄")
EVENTS_STEINFURT = Link("Stadt Steinfurt",
                        "https://www.steinfurt.de/Veranstaltungen.htm",
                        "Veranstaltungen in Steinfurt", "📅")
EVENTS_MUENSTER = Link("Stadt Münster", "https://www.stadt-muenster.de/",
                       "Events & Stadtinfos Münster", "🏙️")
FH_MUENSTER = Link("FH Münster", "https://www.fh-muenster.de/",
                   "Offizielle Hochschulseite", "🎓")
MYFH = Link("myFH", "https://myfh.fh-muenster.de/",
            "Studierendenportal", "🧑‍🎓")
LIBRARY = Link("Bibliothek", "https://www.fh-muenster.de/bibliothek/",
               "Medien & Lernplätze", "📚")
STUDIERENDENWERK = Link("Studierendenwerk", "https://www.stw-muenster.de/",
                        "Mensa, Wohnen, BAföG", "🏠")
HOCHSCHULSPORT = Link("Hochschulsport",
                      "https://www.uni-muenster.de/Hochschulsport/",
                      "Sportangebote", "🏃")
DWD = Link("Deutscher Wetterdienst", "https://www.dwd.de/",
           "Offizielle Warnungen", "🌦️")
OPEN_METEO = Link("Open-Meteo", "https://open-meteo.com/",
                  "Quelle der Wetterdaten", "🌍")

PORTALS = [FH_MUENSTER, MYFH, LIBRARY, STUDIERENDENWERK, HOCHSCHULSPORT]
QUICK_LINKS = [MENSA, TRANSPORT, EVENTS_STEINFURT]
EVENT_LINKS = [EVENTS_STEINFURT, EVENTS_MUENSTER, FH_MUENSTER]
