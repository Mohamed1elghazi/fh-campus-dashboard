"""Wiederverwendbare UI-Bausteine (DRY: einmal bauen, überall nutzen)."""
from __future__ import annotations

from collections.abc import Sequence

import streamlit as st
import streamlit.components.v1 as components

import config
from config import Link


def page_header(title: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div style="margin:0 0 0.15rem">
          <div style="color:#087F5B;font-size:.78rem;font-weight:800;
                      letter-spacing:.09em;text-transform:uppercase;margin-bottom:.45rem">
            FH Campus
          </div>
          <h1 style="margin:0">{title}</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if subtitle:
        st.caption(subtitle)


def link_card(link: Link, button_label: str = "Öffnen") -> None:
    """Eine Karte mit Titel, Beschreibung und Link-Button."""
    with st.container(border=True):
        icon_col, text_col = st.columns([1, 5])
        with icon_col:
            st.markdown(
                f"""
                <div style="width:44px;height:44px;border-radius:12px;
                            display:grid;place-items:center;background:#E8F3EE;
                            font-size:1.25rem;border:1px solid #D5E6DD">
                  {link.icon}
                </div>
                """,
                unsafe_allow_html=True,
            )
        with text_col:
            st.markdown(
                f"<div style='font-size:1.05rem;font-weight:700;line-height:1.2'>{link.label}</div>",
                unsafe_allow_html=True,
            )
            if link.description:
                st.caption(link.description)
        st.link_button(button_label, link.url, use_container_width=True)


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
