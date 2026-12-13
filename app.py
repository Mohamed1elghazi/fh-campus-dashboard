"""Einstiegspunkt:  streamlit run app.py

Hier passiert nur Verdrahtung: Seitenkonfiguration, Styling, Navigation.
Die eigentliche Logik steckt in services/, ui/ und views/.
"""
import streamlit as st

import config


import subprocess
import sys
import streamlit as st
from streamlit import runtime
from ui.styles import inject_styles
from views import about, dashboard, events, fh, mensa, planner, transport, weather



if __name__ == "__main__" and not runtime.exists():
    try:
        subprocess.run(
            [sys.executable, "-m", "streamlit", "run", __file__, *sys.argv[1:]]
        )
    except KeyboardInterrupt:
        pass
    sys.exit()


# Muss der ERSTE Streamlit-Aufruf sein.
st.set_page_config(page_title=config.APP_NAME, page_icon="🎓", layout="wide")
inject_styles()

navigation = st.navigation(
    {
        "Campus": [
            st.Page(dashboard.render, title="Dashboard", icon="🏠",
                    url_path="dashboard", default=True),
            st.Page(planner.render, title="Tagesplan", icon="🗓️",
                    url_path="tagesplan"),
            st.Page(mensa.render, title="Mensa", icon="🍽️", url_path="mensa"),
            st.Page(transport.render, title="Deutsche Bahn", icon="🚄",
                    url_path="mobilitaet"),
            st.Page(events.render, title="Veranstaltungen", icon="📅",
                    url_path="events"),
            st.Page(weather.render, title="Wetter", icon="🌤️",
                    url_path="wetter"),
        ],
        "Hochschule": [
            st.Page(fh.render, title="FH Münster", icon="🎓", url_path="fh"),
            st.Page(about.render, title="Über das Projekt", icon="ℹ️",
                    url_path="ueber"),
        ],
    }
)

with st.sidebar:
    st.divider()
    st.markdown("### 🎓 FH CAMPUS")
    st.caption("STEINFURT · MÜNSTER")
    st.caption(f"Version {config.APP_VERSION}")

navigation.run()
