import config
from ui.components import footer, link_grid, page_header


def render() -> None:
    page_header("📅 Veranstaltungen", "Entdecke Steinfurt und Münster")
    link_grid(config.EVENT_LINKS)
    footer()
