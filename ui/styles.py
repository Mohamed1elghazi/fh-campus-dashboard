"""Globales Styling mit einer ruhigen, macOS-inspirierten Oberfläche."""
import streamlit as st

_CSS = """
<style>
:root {
    --mac-bg: #F5F5F7;
    --mac-card: rgba(255, 255, 255, 0.82);
    --mac-border: rgba(0, 0, 0, 0.09);
    --mac-text: #1D1D1F;
    --mac-muted: #6E6E73;
    --mac-blue: #007AFF;
    --mac-shadow: 0 12px 32px rgba(0, 0, 0, 0.06);
}

html,
body,
[class*="stApp"] {
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display",
                 "SF Pro Text", "Segoe UI", sans-serif;
    color: var(--mac-text);
}

.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(0, 122, 255, 0.07), transparent 28%),
        radial-gradient(circle at 88% 18%, rgba(175, 82, 222, 0.05), transparent 24%),
        var(--mac-bg);
}

.block-container {
    max-width: 1220px;
    padding: 2.25rem 2.25rem 3.5rem;
}

h1,
h2,
h3 {
    color: var(--mac-text);
    letter-spacing: -0.025em;
}

h1 {
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 700;
}

h2 {
    font-size: 1.45rem;
    font-weight: 650;
}

h3 {
    font-size: 1.1rem;
    font-weight: 600;
}

[data-testid="stCaptionContainer"] {
    color: var(--mac-muted);
}

[data-testid="stSidebar"] {
    background: rgba(247, 247, 249, 0.78);
    border-right: 1px solid var(--mac-border);
    backdrop-filter: blur(22px) saturate(180%);
    -webkit-backdrop-filter: blur(22px) saturate(180%);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.25rem;
}

[data-testid="stSidebarNav"] {
    gap: 0.25rem;
}

[data-testid="stSidebarNav"] a {
    border-radius: 10px;
    color: var(--mac-text);
    padding: 0.55rem 0.7rem;
    transition: background 150ms ease, transform 150ms ease;
}

[data-testid="stSidebarNav"] a:hover {
    background: rgba(0, 122, 255, 0.08);
    transform: translateX(2px);
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: rgba(0, 122, 255, 0.12);
    color: var(--mac-blue);
    font-weight: 600;
}

[data-testid="stMetric"] {
    background: var(--mac-card);
    padding: 1rem 1.1rem;
    border-radius: 18px;
    border: 1px solid var(--mac-border);
    box-shadow: var(--mac-shadow);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
}

[data-testid="stMetricLabel"] {
    color: var(--mac-muted);
}

[data-testid="stMetricValue"] {
    color: var(--mac-text);
    font-weight: 650;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 18px;
}

[data-testid="stVerticalBlockBorderWrapper"] > div {
    border-radius: 18px;
}

[data-testid="stForm"],
[data-testid="stExpander"],
[data-testid="stNotification"],
[data-testid="stAlert"] {
    background: var(--mac-card);
    border: 1px solid var(--mac-border);
    border-radius: 18px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.04);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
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
    border: 1px solid var(--mac-border);
    border-radius: 10px;
    min-height: 2.45rem;
    font-weight: 550;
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
    background: var(--mac-blue);
    border-color: var(--mac-blue);
    color: #FFFFFF;
}

div[data-testid="stTextInput"] input,
div[data-testid="stDateInput"] input,
div[data-testid="stTimeInput"] input {
    background: rgba(255, 255, 255, 0.72);
    border: 1px solid var(--mac-border);
    border-radius: 10px;
    color: var(--mac-text);
    box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.025);
}

div[data-testid="stTextInput"] input:focus,
div[data-testid="stDateInput"] input:focus,
div[data-testid="stTimeInput"] input:focus {
    border-color: var(--mac-blue);
    box-shadow: 0 0 0 3px rgba(0, 122, 255, 0.14);
}

hr {
    border-color: var(--mac-border);
    margin: 1.8rem 0;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1.25rem 1rem 2.5rem;
    }

    [data-testid="stMetric"] {
        border-radius: 14px;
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
