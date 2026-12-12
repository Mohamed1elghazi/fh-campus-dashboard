import streamlit as st

import config
from ui.components import footer, link_card, page_header


def render() -> None:
    page_header("Über das Projekt", f"{config.APP_NAME} {config.APP_VERSION}")
    st.markdown("""
### Technologien
- Python & Streamlit
- Open-Meteo (Wetterdaten, ohne API-Key)
- Requests, Pandas

### Datenschutz
- Keine Speicherung von FH-Passwörtern
- Keine persönlichen Studentendaten
- Ausschließlich öffentliche Informationsquellen

### Betrieb
Läuft lokal auf einem eigenen Windows-11-PC.
""")
    link_card(config.OPEN_METEO, "Zur Quelle")
    footer()
