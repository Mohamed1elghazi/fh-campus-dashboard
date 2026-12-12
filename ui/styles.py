"""Globales Styling. Farben stehen in .streamlit/config.toml,
hier nur Feinschliff, den das Theme nicht abdeckt."""
import streamlit as st

_CSS = """
<style>
[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 14px 16px;
    border-radius: 14px;
    border: 1px solid #E5EBF0;
}
[data-testid="stSidebar"] { border-right: 1px solid #E5EBF0; }
h1, h2, h3 { color: #18344D; }
.block-container { padding-top: 2rem; max-width: 1200px; }
</style>
"""


def inject_styles() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)
