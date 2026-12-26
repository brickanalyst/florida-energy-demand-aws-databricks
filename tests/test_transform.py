import pandas as pd

from src.transform import (
    build_florida_gold_dataset,
    transform_florida_population,
    transform_florida_weather,
)


def test_transform_florida_population_interpolates_and_projects():
    df_pop = pd.DataFrame(
        {
            "Name": ["Florida", "Florida", "Florida", "Florida"],
            "Year": [1990, 2000, 2010, 2020],
            "Resident Population": ["12,937,926", "15,982,378", "18,801,310", "21,538,187"],
        }
    )
    out = transform_florida_population(df_pop, max_year=2024)
    assert out["year"].min() == 1997
    assert out["year"].max() == 2024
    assert len(out) == 28
    assert out["resident_population"].isna().sum() == 0
    assert out.loc[out["year"] == 2020, "resident_population"].iloc[0] == 21538187.0
    assert out.loc[out["year"] == 2024, "resident_population"].iloc[0] > 21538187.0


def test_transform_florida_weather_parses_units():
    df_weather = pd.DataFrame(
        {
            "Year": [2024],
            "Avg High": ["82.2°F"],
            "Avg Temp": ["75.2°F"],
            "Avg Low": ["68.2°F"],
            "Hottest Day": ["104.4°F"],
            "Coldest Day": ["18.1°F"],
            "Rainfall (mm)": [1352],
            "Avg Humidity": [0.77],
            "Avg Wind": ["2.7 m/s"],
        }
    )
    out = transform_florida_weather(df_weather)
    assert out["avg_temp_f"].iloc[0] == 75.2
    assert out["avg_wind_ms"].iloc[0] == 2.7


def test_build_florida_gold_dataset_joins_cleanly():
    df_tot = pd.DataFrame({"State": ["FL"], 1997: [3500000], 2024: [4357609]})
    df_gdp = pd.DataFrame({"State": ["FL"], 1997: [500000.0], 2024: [1352275.1]})
    df_int = pd.DataFrame({"State": ["FL"], 1997: [7.0], 2024: [3.22]})
    df_pop = pd.DataFrame(
        {
            "Name": ["Florida", "Florida", "Florida", "Florida"],
            "Year": [1990, 2000, 2010, 2020],
            "Resident Population": ["12,937,926", "15,982,378", "18,801,310", "21,538,187"],
        }
    )
    df_weather = pd.DataFrame(
        {
            "Year": [1997, 2024],
            "Avg High": ["80.1°F", "82.2°F"],
            "Avg Temp": ["73.4°F", "75.2°F"],
            "Avg Low": ["66.7°F", "68.2°F"],
            "Hottest Day": ["102.4°F", "104.4°F"],
            "Coldest Day": ["20.5°F", "18.1°F"],
            "Rainfall (mm)": [1556, 1352],
            "Avg Humidity": [0.78, 0.77],
            "Avg Wind": ["2.7 m/s", "2.7 m/s"],
        }
    )
    gold = build_florida_gold_dataset(df_tot, df_gdp, df_int, df_pop, df_weather)
    assert len(gold) == 2
    assert list(gold["year"]) == [1997, 2024]
    assert gold["state"].unique().tolist() == ["FL"]