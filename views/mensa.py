import config
from ui.components import embed, footer, link_card, page_header


def render() -> None:
    page_header(f"🍽️ {config.MENSA.label}", "Aktueller Speiseplan")
    embed(config.MENSA, height=750)
    link_card(config.STUDIERENDENWERK, "Offizielle Informationen")
    footer()
