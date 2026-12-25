import pytest

from src.transformation_rules import (
    calculate_cagr,
    parse_fahrenheit,
    parse_population,
    parse_wind_ms,
    project_value,
)


def test_parse_fahrenheit():
    assert parse_fahrenheit("75.2°F") == 75.2
    assert parse_fahrenheit(" 82.8 °F ") == 82.8
    assert parse_fahrenheit(70) == 70.0


def test_parse_wind_ms():
    assert parse_wind_ms("2.5 m/s") == 2.5
    assert parse_wind_ms(3.0) == 3.0


def test_parse_population():
    assert parse_population("21,538,187") == 21538187.0
    assert parse_population(18801310) == 18801310.0


def test_calculate_cagr():
    cagr = calculate_cagr(100.0, 121.0, 2)
    assert round(cagr, 4) == 0.1000


def test_calculate_cagr_invalid_raises():
    with pytest.raises(ValueError):
        calculate_cagr(0.0, 100.0, 5)


def test_project_value():
    assert round(project_value(100.0, 0.10, 2), 2) == 121.00