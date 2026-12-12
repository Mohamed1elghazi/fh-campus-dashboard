"""Tests der reinen Logik:  pytest"""
from datetime import date, datetime

import utils
from services.weather import describe, parse_report
from views.transport import build_directions_url

SAMPLE = {
    "current": {
        "temperature_2m": 8.4, "apparent_temperature": 5.1,
        "relative_humidity_2m": 81, "wind_speed_10m": 14.2, "weather_code": 61,
    },
    "daily": {
        "time": ["2026-12-13", "2026-12-14"],
        "weather_code": [61, 3],
        "temperature_2m_max": [9.0, 7.5],
        "temperature_2m_min": [4.0, 2.1],
        "precipitation_probability_max": [80, None],
    },
}


def test_parse_report():
    report = parse_report(SAMPLE)
    assert report.current.temperature == 8.4
    assert report.current.description == "Leichter Regen"
    assert len(report.daily) == 2
    assert report.daily[0].day == date(2026, 12, 13)
    assert report.daily[1].rain_probability == 0  # None -> 0


def test_unknown_code():
    assert describe(12345)[0] == "Unbekannt"


def test_greeting():
    assert utils.greeting(datetime(2026, 1, 1, 8)) == "Guten Morgen"
    assert utils.greeting(datetime(2026, 1, 1, 14)) == "Guten Tag"
    assert utils.greeting(datetime(2026, 1, 1, 19)) == "Guten Abend"
    assert utils.greeting(datetime(2026, 1, 1, 2)) == "Gute Nacht"


def test_directions_url_escapes():
    url = build_directions_url(" Münster (Westf) Hbf ", "A&B")
    assert "origin=M%C3%BCnster%20%28Westf%29%20Hbf" in url
    assert "destination=A%26B" in url
