"""Wetterseite: aktuelle Werte, 5-Tage-Vorhersage, Temperaturverlauf."""
import pandas as pd
import streamlit as st

import config
import utils
from services.weather import get_weather
from ui.components import footer, link_card, page_header


def render() -> None:
    page_header(f"🌤️ Wetter {config.LOCATION_NAME}", "Aktuell und die nächsten Tage")

    report = get_weather()
    if report is None:
        st.error("Wetterdaten nicht verfügbar. Bitte später erneut versuchen.")
        link_card(config.DWD, "Zum DWD")
        footer()
        return

    cur = report.current
    st.subheader(f"{cur.icon} {cur.description}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Temperatur", f"{cur.temperature:.1f} °C")
    c2.metric("Gefühlt", f"{cur.feels_like:.1f} °C")
    c3.metric("Luftfeuchtigkeit", f"{cur.humidity} %")
    c4.metric("Wind", f"{cur.wind_speed:.0f} km/h")

    st.divider()
    st.subheader("Vorhersage")
    cols = st.columns(len(report.daily))
    for col, day in zip(cols, report.daily):
        with col, st.container(border=True):
            st.markdown(f"**{utils.format_day(day.day)}**")
            st.markdown(f"## {day.icon}")
            st.write(f"{day.temp_max:.0f}° / {day.temp_min:.0f}°")
            st.caption(f"🌧️ {day.rain_probability} %")

    chart = pd.DataFrame(
        {
            "Max (°C)": [d.temp_max for d in report.daily],
            "Min (°C)": [d.temp_min for d in report.daily],
        },
        index=[utils.format_day(d.day) for d in report.daily],
    )
    st.line_chart(chart)

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        link_card(config.DWD, "Zum DWD")
    with col2:
        link_card(config.OPEN_METEO, "Zur Quelle")
    footer()
