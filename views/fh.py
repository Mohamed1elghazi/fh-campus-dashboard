import config
from ui.components import footer, link_grid, page_header


def render() -> None:
    page_header("🎓 FH Münster", "Deine Hochschulportale")
    link_grid(config.PORTALS)
    footer()
