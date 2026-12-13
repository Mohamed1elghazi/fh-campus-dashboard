import streamlit as st

import config
import utils
from services.mensa import get_menu
from ui.components import footer, page_header


def _format_price(value: float) -> str:
    return f"{value:.2f} €".replace(".", ",")


def render() -> None:
    page_header(f"🍽️ {config.MENSA.label}", "Aktuelle Gerichte, Preise und Hinweise")

    controls_col, content_col = st.columns([1, 3], gap="large")
    with controls_col:
        with st.container(border=True):
            st.markdown("**Datum**")
            selected_day = st.date_input(
                "Tag auswählen",
                value=utils.now().date(),
                key="mensa_selected_day",
                label_visibility="collapsed",
            )
            st.caption("Speiseplan für den gewählten Tag")
    with content_col:
        st.markdown("### Angebot")
        st.caption("Hauptgerichte und Beilagen in übersichtlicher Darstellung")

    menu = get_menu(selected_day)

    if menu is None:
        st.error("Der Speiseplan konnte nicht geladen werden.")
        st.link_button("Speiseplan in der Mensa-App öffnen", config.MENSA.url)
        footer()
        return

    st.caption(
        f"Datenquelle: Mensa-ST · Aktualisiert über die öffentliche API "
        f"für {utils.format_day(menu.day)}"
    )

    if not menu.meals:
        st.info("Für diesen Tag ist kein Speiseplan verfügbar.")
        st.link_button("Mensa-App öffnen", config.MENSA.url)
        footer()
        return

    main_meals = [meal for meal in menu.meals if meal.category == "Hauptkomponenten"]
    side_meals = [meal for meal in menu.meals if meal.category != "Hauptkomponenten"]

    if main_meals:
        st.subheader("Hauptkomponenten")
        for meal in main_meals:
            _meal_card(meal)

    if side_meals:
        st.subheader("Beilagen")
        for meal in side_meals:
            _meal_card(meal)

    st.link_button("Mensa-App öffnen", config.MENSA.url)
    footer()


def _meal_card(meal) -> None:
    with st.container(border=True):
        label_col, price_col = st.columns([4, 1])
        label_col.markdown(f"### {meal.name}")
        price_col.markdown(
            f"**{_format_price(meal.student_price)}**  \n"
            f"<small>Studierende</small>",
            unsafe_allow_html=True,
        )

        badges = []
        if meal.is_vegan:
            badges.append("Vegan")
        elif meal.is_vegetarian:
            badges.append("Vegetarisch")
        if meal.contains_pork:
            badges.append("Schwein")
        if meal.contains_alcohol:
            badges.append("Alkohol")
        if badges:
            st.caption(" · ".join(badges))

        if meal.employee_price is not None:
            st.caption(f"Bedienstete: {_format_price(meal.employee_price)}")

        with st.expander("Allergene und Hinweise"):
            if meal.notes:
                for note in meal.notes:
                    st.write(f"- {note}")
            else:
                st.write("Keine zusätzlichen Hinweise verfügbar.")
