"""Verbindungssuche: baut einen Google-Maps-ÖPNV-Link aus Start und Ziel."""
from urllib.parse import quote

import streamlit as st

import config
from ui.components import footer, page_header

DEFAULT_START = "Steinfurt-Burgsteinfurt"
DEFAULT_DESTINATION = "Münster (Westf) Hbf"


def build_directions_url(start: str, destination: str) -> str:
    """Reine Funktion – leicht testbar. quote() maskiert Sonderzeichen."""
    return (
        "https://www.google.com/maps/dir/?api=1"
        f"&origin={quote(start.strip(), safe='')}"
        f"&destination={quote(destination.strip(), safe='')}"
        "&travelmode=transit"
    )


def render() -> None:
    page_header("🚆 Mobilität", "Verbindungen planen")

    with st.form("route_form"):
        col1, col2 = st.columns(2)
        start = col1.text_input("Start", DEFAULT_START)
        destination = col2.text_input("Ziel", DEFAULT_DESTINATION)
        submitted = st.form_submit_button("Verbindung suchen")

    if submitted:
        if start.strip() and destination.strip():
            st.success("Route bereit.")
            st.link_button("Fahrplan öffnen",
                           build_directions_url(start, destination))
        else:
            st.warning("Bitte Start und Ziel eingeben.")

    st.divider()
    st.subheader("Weitere Auskunft")
    col1, col2 = st.columns(2)
    col1.link_button(config.TRANSPORT.label, config.TRANSPORT.url)
    col2.link_button(config.DEUTSCHE_BAHN.label, config.DEUTSCHE_BAHN.url)
    footer()
