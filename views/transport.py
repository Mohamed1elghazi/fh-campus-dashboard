import streamlit as st

import config
from ui.components import footer, page_header


def render() -> None:
    page_header("🚄 Deutsche Bahn", "Reiseplanung und aktuelle Verbindungen")
    st.write(
        "Plane deine Fahrt direkt in der Deutschen-Bahn-App oder auf der "
        "offiziellen Website."
    )
    st.link_button("Deutsche Bahn öffnen", config.DEUTSCHE_BAHN.url)
    footer()
