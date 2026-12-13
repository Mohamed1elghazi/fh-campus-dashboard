"""Startseite: Begrüßung, Wetter-Kurzüberblick, Schnellzugriffe."""
import streamlit as st

import config
import utils
from services.weather import get_weather
from ui.components import footer, link_grid, page_header


def render() -> None:
    moment = utils.now()
    page_header(f"{utils.greeting(moment)}! 👋",
                f"{moment:%d.%m.%Y, %H:%M} Uhr · Dein digitaler Campus-Assistent")

    report = get_weather()
    if report:
        cur = report.current
        hero_col, status_col = st.columns([3, 2], gap="medium")
        with hero_col:
            st.markdown(
                f"""
                <div class="campus-hero">
                  <div class="campus-hero-eyebrow">{config.LOCATION_NAME} · Jetzt</div>
                  <div class="campus-hero-weather">
                    <div class="campus-hero-icon">{cur.icon}</div>
                    <div>
                      <div class="campus-hero-main">{cur.temperature:.1f} °C</div>
                      <div class="campus-hero-detail">
                        {cur.description} · gefühlt {cur.feels_like:.1f} °C
                      </div>
                    </div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with status_col:
            with st.container(border=True):
                st.markdown("**Campus-Status**")
                st.markdown(
                    "<div style='font-size:1.3rem;font-weight:750;margin:.15rem 0'>Bereit für den Tag</div>",
                    unsafe_allow_html=True,
                )
                st.caption("Wetter, Mensa und Verbindungen sind an einem Ort verfügbar.")
        c1, c2, c3 = st.columns(3)
        c1.metric("Luftfeuchtigkeit", f"{cur.humidity} %")
        c2.metric("Wind", f"{cur.wind_speed:.0f} km/h")
        c3.metric("Gefühlt", f"{cur.feels_like:.1f} °C")
    else:
        st.info("Wetterdaten aktuell nicht verfügbar.")

    st.markdown("## Schnellzugriffe")
    st.caption("Die wichtigsten Angebote für deinen Alltag")
    link_grid(config.QUICK_LINKS)

    st.divider()
    st.markdown("## Hochschulportale")
    st.caption("Direkter Zugang zu Studierenden- und Hochschulservices")
    link_grid(config.PORTALS)
    footer()
