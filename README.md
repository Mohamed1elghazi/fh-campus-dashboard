# FH Campus Dashboard

Streamlit-Dashboard für den Campus Steinfurt (FH Münster).

## Start
    pip install -r requirements.txt
    streamlit run app.py
Unter Windows alternativ: `run.bat` doppelklicken.

## Tests
    pip install -r requirements-dev.txt
    pytest

## Struktur
    app.py        Einstieg & Navigation
    config.py     Konstanten & Links
    utils.py      Zeit & Begrüßung
    services/     Datenquellen (Wetter)
    ui/           Styling & Komponenten
    views/        Eine Datei pro Seite (inkl. Tagesplan)
    tests/        Automatische Tests
