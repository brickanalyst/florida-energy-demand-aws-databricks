import pandas as pd

from src.config import END_YEAR, START_YEAR, TARGET_STATE_ABBR, TARGET_STATE_NAME
from src.transformation_rules import (
    calculate_cagr,
    parse_fahrenheit,
    parse_population,
    parse_wind_ms,
    project_value,
)


def _melt_state_sheet(df: pd.DataFrame, state_abbr: str, value_name: str) -> pd.DataFrame:
    row = df[df["State"] == state_abbr].copy()
    year_cols = [c for c in row.columns if c != "State"]
    melted = row.melt(id_vars=["State"], value_vars=year_cols, var_name="year", value_name=value_name)
    melted["year"] = melted["year"].astype(int)
    melted[value_name] = melted[value_name].astype(float)
    return melted.drop(columns=["State"])


def transform_florida_eia(df_tot: pd.DataFrame, df_gdp: pd.DataFrame, df_int: pd.DataFrame) -> pd.DataFrame:
    tot = _melt_state_sheet(df_tot, TARGET_STATE_ABBR, "total_energy_billion_btu")
    gdp = _melt_state_sheet(df_gdp, TARGET_STATE_ABBR, "real_gdp_million_2017_usd")
    intensity = _melt_state_sheet(df_int, TARGET_STATE_ABBR, "energy_intensity_kbtu_per_usd")
    merged = tot.merge(gdp, on="year", how="inner").merge(intensity, on="year", how="inner")
    return merged[(merged["year"] >= START_YEAR) & (merged["year"] <= END_YEAR)].sort_values("year").reset_index(drop=True)


def transform_florida_population(df_pop: pd.DataFrame, max_year: int = END_YEAR) -> pd.DataFrame:
    fl = df_pop[df_pop["Name"] == TARGET_STATE_NAME].copy()
    fl["year"] = fl["Year"].astype(int)
    fl["resident_population"] = fl["Resident Population"].apply(parse_population)
    fl = fl[["year", "resident_population"]].sort_values("year").reset_index(drop=True)

    # Linearly interpolate annual values between decennial censuses (1990-2020)
    annual = pd.DataFrame({"year": range(1990, 2021)}).merge(fl, on="year", how="left")
    annual["resident_population"] = annual["resident_population"].interpolate(method="linear")

    # Project 2021+ using 2010-2020 CAGR
    pop_2010 = float(annual.loc[annual["year"] == 2010, "resident_population"].iloc[0])
    pop_2020 = float(annual.loc[annual["year"] == 2020, "resident_population"].iloc[0])
    cagr = calculate_cagr(pop_2010, pop_2020, 10)

    future_rows = [
        {"year": y, "resident_population": project_value(pop_2020, cagr, y - 2020)}
        for y in range(2021, max_year + 1)
    ]
    full = pd.concat([annual, pd.DataFrame(future_rows)], ignore_index=True)
    return full[(full["year"] >= START_YEAR) & (full["year"] <= max_year)].reset_index(drop=True)


def transform_florida_weather(df_weather: pd.DataFrame) -> pd.DataFrame:
    df = df_weather.copy()
    out = pd.DataFrame(
        {
            "year": df["Year"].astype(int),
            "avg_high_f": df["Avg High"].apply(parse_fahrenheit),
            "avg_temp_f": df["Avg Temp"].apply(parse_fahrenheit),
            "avg_low_f": df["Avg Low"].apply(parse_fahrenheit),
            "hottest_day_f": df["Hottest Day"].apply(parse_fahrenheit),
            "coldest_day_f": df["Coldest Day"].apply(parse_fahrenheit),
            "rainfall_mm": df["Rainfall (mm)"].astype(float),
            "avg_humidity": df["Avg Humidity"].astype(float),
            "avg_wind_ms": df["Avg Wind"].apply(parse_wind_ms),
        }
    )
    return out.sort_values("year").reset_index(drop=True)


def build_florida_gold_dataset(
    df_tot: pd.DataFrame,
    df_gdp: pd.DataFrame,
    df_int: pd.DataFrame,
    df_pop: pd.DataFrame,
    df_weather: pd.DataFrame,
) -> pd.DataFrame:
    eia = transform_florida_eia(df_tot, df_gdp, df_int)
    pop = transform_florida_population(df_pop, max_year=END_YEAR)
    weather = transform_florida_weather(df_weather)
    gold = eia.merge(pop, on="year", how="inner").merge(weather, on="year", how="inner")
    gold["state"] = TARGET_STATE_ABBR
    return gold.sort_values("year").reset_index(drop=True)