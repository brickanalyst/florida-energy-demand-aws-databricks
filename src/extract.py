import pandas as pd

from src.config import EIA_FILE, POPULATION_FILE, WEATHER_FILE


def extract_eia_data(filepath=EIA_FILE) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Read Total consumption, Real GDP, and Energy intensity sheets from EIA Excel."""
    xls = pd.ExcelFile(filepath)
    df_tot = pd.read_excel(xls, sheet_name="Total consumption", skiprows=2)
    df_gdp = pd.read_excel(xls, sheet_name="Real GDP", skiprows=2)
    df_int = pd.read_excel(xls, sheet_name="Energy consumption per real GDP", skiprows=2)
    return df_tot, df_gdp, df_int


def extract_population_data(filepath=POPULATION_FILE) -> pd.DataFrame:
    """Read decennial U.S. Census apportionment CSV."""
    return pd.read_csv(filepath)


def extract_weather_data(filepath=WEATHER_FILE) -> pd.DataFrame:
    """Read Florida annual weather history Excel."""
    return pd.read_excel(filepath, sheet_name="Sheet1")