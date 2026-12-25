from typing import Any

from pydantic import ValidationError

from src.models import FloridaWeatherRecord
from src.transformation_rules import parse_fahrenheit, parse_wind_ms


def validate_weather_row(raw_row: dict[str, Any]) -> tuple[dict[str, Any] | None, str | None]:
    """Normalize and validate one raw Florida weather row.

    Returns (clean_dict, None) if valid, or (None, error_message) if invalid.
    """
    try:
        record = FloridaWeatherRecord(
            year=int(raw_row["Year"]),
            avg_high_f=parse_fahrenheit(raw_row["Avg High"]),
            avg_temp_f=parse_fahrenheit(raw_row["Avg Temp"]),
            avg_low_f=parse_fahrenheit(raw_row["Avg Low"]),
            hottest_day_f=parse_fahrenheit(raw_row["Hottest Day"]),
            coldest_day_f=parse_fahrenheit(raw_row["Coldest Day"]),
            rainfall_mm=float(raw_row["Rainfall (mm)"]),
            avg_humidity=float(raw_row["Avg Humidity"]),
            avg_wind_ms=parse_wind_ms(raw_row["Avg Wind"]),
        )
        return record.model_dump(), None
    except (KeyError, ValueError, TypeError, ValidationError) as exc:
        return None, str(exc)