"""Startseite: Begrüßung, Wetter-Kurzüberblick, Schnellzugriffe."""
import streamlit as st

import config
import utils
from services.weather import get_weather
from ui.components import embed, footer, link_grid, page_header


def render() -> None:
    moment = utils.now()
    page_header(f"{utils.greeting(moment)}! 👋",
                f"{moment:%d.%m.%Y, %H:%M} Uhr · Dein digitaler Campus-Assistent")

    report = get_weather()
    if report:
        cur = report.current
        c1, c2, c3, c4 = st.columns(4)
        c1.metric(f"{cur.icon} Temperatur", f"{cur.temperature:.1f} °C",
                  help=f"{cur.description}, gefühlt {cur.feels_like:.1f} °C")
        c2.metric("💧 Luftfeuchtigkeit", f"{cur.humidity} %")
        c3.metric("💨 Wind", f"{cur.wind_speed:.0f} km/h")
        c4.metric("🌤️ Wetter", cur.description)
    else:
        st.info("Wetterdaten aktuell nicht verfügbar.")

    st.divider()
    st.subheader("Dein Campus")
    link_grid(config.QUICK_LINKS)

    with st.expander("🍴 Speiseplan direkt anzeigen"):
        embed(config.MENSA, height=500)

    st.divider()
    st.subheader("🎓 Hochschulportale")
    link_grid(config.PORTALS)
    footer()
