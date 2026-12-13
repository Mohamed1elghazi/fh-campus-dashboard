"""Globales Styling für eine ruhige, übersichtliche Campus-Oberfläche."""
import streamlit as st

_CSS = """
<style>
:root {
    --campus-bg: #F4F7F5;
    --campus-card: #FFFFFF;
    --campus-border: #DEE7E2;
    --campus-text: #18322B;
    --campus-muted: #687B74;
    --campus-green: #087F5B;
    --campus-green-soft: #E3F3EC;
    --campus-shadow: 0 10px 30px rgba(24, 50, 43, 0.07);
}

html,
body,
[class*="stApp"] {
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display",
                 "SF Pro Text", "Segoe UI", sans-serif;
    color: var(--campus-text);
}

.stApp {
    background:
        linear-gradient(135deg, rgba(8, 127, 91, 0.035), transparent 34%),
        var(--campus-bg);
}

.block-container {
    max-width: 1180px;
    padding: 2.5rem 2.25rem 4rem;
}

h1,
h2,
h3 {
    color: var(--campus-text);
    letter-spacing: -0.03em;
}

h1 {
    font-size: clamp(2.1rem, 4vw, 3.1rem);
    font-weight: 700;
    line-height: 1.08;
    margin-bottom: 0.35rem;
}

h2 {
    font-size: 1.35rem;
    font-weight: 650;
    margin-top: 0.25rem;
}

h3 {
    font-size: 1.1rem;
    font-weight: 600;
}

[data-testid="stCaptionContainer"] {
    color: var(--campus-muted);
}

[data-testid="stSidebar"] {
    background: rgba(255, 255, 255, 0.94);
    border-right: 1px solid var(--campus-border);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.1rem;
}

[data-testid="stSidebarNav"] {
    gap: 0.18rem;
    margin-top: 0.35rem;
}

[data-testid="stSidebarNav"] a {
    border-radius: 11px;
    color: var(--campus-text);
    padding: 0.62rem 0.75rem;
    margin: 0.08rem 0;
    transition: background 150ms ease, transform 150ms ease;
}

[data-testid="stSidebarNav"] a:hover {
    background: #EEF5F1;
    transform: translateX(1px);
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: var(--campus-green-soft);
    color: var(--campus-green);
    font-weight: 600;
}

[data-testid="stMetric"] {
    background: var(--campus-card);
    padding: 1.05rem 1.1rem;
    border-radius: 16px;
    border: 1px solid var(--campus-border);
    box-shadow: var(--campus-shadow);
}

[data-testid="stMetricLabel"] {
    color: var(--campus-muted);
    font-size: 0.82rem;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--campus-text);
    font-weight: 650;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px;
}

[data-testid="stVerticalBlockBorderWrapper"] > div {
    border-radius: 16px;
}

[data-testid="stContainer"][data-aria-label],
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: transparent;
}

[data-testid="stForm"],
[data-testid="stExpander"],
[data-testid="stNotification"],
[data-testid="stAlert"] {
    background: var(--campus-card);
    border: 1px solid var(--campus-border);
    border-radius: 16px;
    box-shadow: 0 8px 24px rgba(24, 50, 43, 0.04);
}

[data-testid="stForm"] {
    padding: 1.1rem;
}

[data-testid="stExpander"] {
    overflow: hidden;
}

div[data-testid="stButton"] > button,
div[data-testid="stLinkButton"] > a,
div[data-testid="stFormSubmitButton"] > button {
    border: 1px solid var(--campus-border);
    border-radius: 11px;
    min-height: 2.5rem;
    font-weight: 600;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
    transition: transform 120ms ease, box-shadow 120ms ease, background 120ms ease;
}

div[data-testid="stButton"] > button:hover,
div[data-testid="stLinkButton"] > a:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 5px 14px rgba(0, 0, 0, 0.08);
}

div[data-testid="stFormSubmitButton"] > button,
div[data-testid="stLinkButton"] > a[kind="primary"] {
    background: var(--campus-green);
    border-color: var(--campus-green);
    color: #FFFFFF;
}

div[data-testid="stTextInput"] input,
div[data-testid="stDateInput"] input,
div[data-testid="stTimeInput"] input {
    background: #FFFFFF;
    border: 1px solid var(--campus-border);
    border-radius: 11px;
    color: var(--campus-text);
    box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.025);
}

div[data-testid="stTextInput"] input:focus,
div[data-testid="stDateInput"] input:focus,
div[data-testid="stTimeInput"] input:focus {
    border-color: var(--campus-green);
    box-shadow: 0 0 0 3px rgba(8, 127, 91, 0.12);
}

hr {
    border-color: var(--campus-border);
    margin: 1.65rem 0;
}

.campus-hero {
    position: relative;
    overflow: hidden;
    border: 1px solid #D5E4DC;
    border-radius: 20px;
    background: linear-gradient(135deg, #FFFFFF 0%, #EDF7F2 100%);
    padding: 1.25rem 1.35rem;
    margin: 0 0 1.35rem;
}

.campus-hero-eyebrow {
    color: var(--campus-green);
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.09em;
    text-transform: uppercase;
}

.campus-hero-weather {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    margin-top: 0.55rem;
}

.campus-hero-icon {
    font-size: 2.5rem;
    line-height: 1;
}

.campus-hero-main {
    font-size: 1.75rem;
    font-weight: 750;
    line-height: 1.1;
}

.campus-hero-detail {
    color: var(--campus-muted);
    font-size: 0.92rem;
    margin-top: 0.2rem;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1.1rem 1rem 2.5rem;
    }

    [data-testid="stMetric"] {
        border-radius: 14px;
    }

    .campus-hero {
        border-radius: 16px;
        padding: 1.1rem;
    }
}

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        transition-duration: 0.01ms !important;
    }
}
</style>
"""


def inject_styles() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)
