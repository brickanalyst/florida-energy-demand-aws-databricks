def parse_fahrenheit(value: str | float | int) -> float:
    """Strip '°F' and whitespace from temperature strings and cast to float."""
    if isinstance(value, (int, float)):
        return float(value)
    cleaned = str(value).replace("°F", "").replace("°", "").strip()
    return float(cleaned)


def parse_wind_ms(value: str | float | int) -> float:
    """Strip 'm/s' and whitespace from wind speed strings and cast to float."""
    if isinstance(value, (int, float)):
        return float(value)
    cleaned = str(value).replace("m/s", "").strip()
    return float(cleaned)


def parse_population(value: str | float | int) -> float:
    """Strip commas from Census population strings and cast to float."""
    if isinstance(value, (int, float)):
        return float(value)
    cleaned = str(value).replace(",", "").strip()
    return float(cleaned)


def calculate_cagr(start_value: float, end_value: float, years: int) -> float:
    """Compute compound annual growth rate between two values."""
    if start_value <= 0 or end_value <= 0 or years <= 0:
        raise ValueError("Values and years must be positive for CAGR.")
    return (end_value / start_value) ** (1.0 / years) - 1.0


def project_value(base_value: float, cagr: float, years_ahead: int) -> float:
    """Project a metric forward using a compound annual growth rate."""
    return base_value * ((1.0 + cagr) ** years_ahead)