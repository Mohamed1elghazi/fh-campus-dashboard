"""Wiederverwendbare UI-Bausteine (DRY: einmal bauen, überall nutzen)."""
from __future__ import annotations

from collections.abc import Sequence

import streamlit as st
import streamlit.components.v1 as components

import config
from config import Link


def page_header(title: str, subtitle: str = "") -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def link_card(link: Link, button_label: str = "Öffnen") -> None:
    """Eine Karte mit Titel, Beschreibung und Link-Button."""
    with st.container(border=True):
        st.subheader(f"{link.icon} {link.label}")
        if link.description:
            st.write(link.description)
        st.link_button(button_label, link.url)


def link_grid(links: Sequence[Link], columns: int = 3,
              button_label: str = "Öffnen") -> None:
    """Ordnet Link-Karten in einem Raster an."""
    for start in range(0, len(links), columns):
        row = links[start:start + columns]
        cols = st.columns(columns)
        for col, link in zip(cols, row):
            with col:
                link_card(link, button_label)


def embed(link: Link, height: int = 600) -> None:
    """Bettet eine Seite ein. Manche Seiten verbieten das (X-Frame-Options);
    deshalb gibt es IMMER zusätzlich einen Link-Button als Fallback."""
    st.link_button(f"{link.label} in neuem Tab öffnen", link.url)
    components.iframe(link.url, height=height, scrolling=True)
    st.caption("Wird die Seite nicht angezeigt, verbietet der Betreiber "
               "die Einbettung – nutze dann den Button oben.")


def footer() -> None:
    st.divider()
    st.caption(f"{config.APP_NAME.upper()} {config.APP_VERSION} · "
               "Python & Streamlit")
