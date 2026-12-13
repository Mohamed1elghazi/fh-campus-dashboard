"""Tagesplan mit Wetter, eigener Agenda und Campus-Links."""
from datetime import date, time

import streamlit as st

import config
import utils
from services.weather import DailyForecast, get_weather
from ui.components import footer, link_grid, page_header


def forecast_for_day(
    forecasts: list[DailyForecast], selected_day: date
) -> DailyForecast | None:
    """Findet die Vorhersage für einen Tag, falls dieser verfügbar ist."""
    return next(
        (forecast for forecast in forecasts if forecast.day == selected_day),
        None,
    )


def render() -> None:
    page_header("🗓️ Tagesplan", "Wetter, persönliche Planung und Campus-Links an einem Ort")

    selected_day = st.date_input(
        "Tag auswählen",
        value=utils.now().date(),
        key="planner_selected_day",
    )
    day_key = selected_day.isoformat()

    st.subheader(f"🌤️ Wetter für {utils.format_day(selected_day)}")
    report = get_weather()
    if report is None:
        st.info("Wetterdaten sind gerade nicht verfügbar.")
    else:
        forecast = forecast_for_day(report.daily, selected_day)
        if forecast is None:
            st.info("Für diesen Tag liegt keine Vorhersage vor.")
        else:
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Wetter", f"{forecast.icon} {forecast.description}")
            col2.metric("Höchsttemperatur", f"{forecast.temp_max:.0f} °C")
            col3.metric("Tiefsttemperatur", f"{forecast.temp_min:.0f} °C")
            col4.metric("Regenwahrscheinlichkeit", f"{forecast.rain_probability} %")

    st.divider()
    st.subheader(f"📝 Meine Planung für {utils.format_day(selected_day)}")
    agenda = st.session_state.setdefault("planner_agenda", {})
    items = agenda.setdefault(day_key, [])
    st.caption("Einträge bleiben in dieser Browser-Sitzung erhalten.")

    with st.form(f"planner_add_{day_key}", clear_on_submit=True):
        col1, col2 = st.columns([1, 3])
        event_time = col1.time_input("Uhrzeit", value=time(9, 0))
        title = col2.text_input("Termin oder Aufgabe")
        submitted = st.form_submit_button("Zur Planung hinzufügen")

    if submitted:
        if not title.strip():
            st.warning("Bitte einen Termin oder eine Aufgabe eingeben.")
        else:
            items.append({"time": event_time.strftime("%H:%M"), "title": title.strip()})
            items.sort(key=lambda item: item["time"])
            st.success("Zur Tagesplanung hinzugefügt.")

    if not items:
        st.info("Für diesen Tag gibt es noch keine eigenen Einträge.")
    else:
        for index, item in enumerate(items):
            time_col, title_col, remove_col = st.columns([1, 5, 1])
            time_col.write(item["time"])
            title_col.write(item["title"])
            if remove_col.button("Entfernen", key=f"planner_remove_{day_key}_{index}"):
                items.pop(index)
                st.rerun()

    st.divider()
    st.subheader("🍽️ Mensa")
    st.caption("Der aktuelle Speiseplan ist direkt auf der Mensa-Seite verfügbar.")
    st.link_button("Speiseplan öffnen", config.MENSA.url)

    st.divider()
    st.subheader("📅 Veranstaltungen")
    st.caption("Offizielle Veranstaltungsseiten; Termine werden nicht direkt importiert.")
    link_grid(config.EVENT_LINKS)

    footer()
