from src.validation import validate_weather_row


def test_validate_weather_row_valid():
    raw = {
        "Year": 2024,
        "Avg High": "82.2°F",
        "Avg Temp": "75.2°F",
        "Avg Low": "68.2°F",
        "Hottest Day": "104.4°F",
        "Coldest Day": "18.1°F",
        "Rainfall (mm)": 1352,
        "Avg Humidity": 0.77,
        "Avg Wind": "2.7 m/s",
    }
    clean, error = validate_weather_row(raw)
    assert error is None
    assert clean is not None
    assert clean["year"] == 2024
    assert clean["avg_temp_f"] == 75.2
    assert clean["avg_wind_ms"] == 2.7


def test_validate_weather_row_invalid_humidity():
    raw = {
        "Year": 2024,
        "Avg High": "82.2°F",
        "Avg Temp": "75.2°F",
        "Avg Low": "68.2°F",
        "Hottest Day": "104.4°F",
        "Coldest Day": "18.1°F",
        "Rainfall (mm)": 1352,
        "Avg Humidity": 1.5,  # invalid: > 1.0
        "Avg Wind": "2.7 m/s",
    }
    clean, error = validate_weather_row(raw)
    assert clean is None
    assert error is not None


def test_validate_weather_row_missing_column():
    raw = {"Year": 2024}
    clean, error = validate_weather_row(raw)
    assert clean is None
    assert error is not None