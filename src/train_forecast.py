import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_percentage_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.config import FORECAST_END_YEAR, FORECAST_START_YEAR
from src.transformation_rules import calculate_cagr, project_value

# Deliberately excludes energy_intensity_kbtu_per_usd to avoid target leakage
FEATURE_COLS = ["real_gdp_million_2017_usd", "resident_population", "avg_temp_f", "avg_humidity"]
TARGET_COL = "total_energy_billion_btu"


def train_and_forecast(gold_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Train a regularized linear model (Ridge) on 1997-2024 and forecast 2025-2030."""
    df = gold_df.sort_values("year").reset_index(drop=True)
    X = df[FEATURE_COLS]
    y = df[TARGET_COL]

    # Simple chronological holdout (last 5 years) for evaluation
    train_df = df[df["year"] <= 2019]
    test_df = df[df["year"] >= 2020]

    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
    model.fit(train_df[FEATURE_COLS], train_df[TARGET_COL])
    preds_test = model.predict(test_df[FEATURE_COLS])

    metrics = {
        "holdout_years": "2020-2024",
        "mape": round(float(mean_absolute_percentage_error(test_df[TARGET_COL], preds_test)), 4),
        "r2": round(float(r2_score(test_df[TARGET_COL], preds_test)), 4),
    }

    # Refit on full 1997-2024 history for forward projection
    model.fit(X, y)

    last_year = int(df["year"].max())
    gdp_cagr = calculate_cagr(float(df["real_gdp_million_2017_usd"].iloc[-6]), float(df["real_gdp_million_2017_usd"].iloc[-1]), 5)
    pop_cagr = calculate_cagr(float(df["resident_population"].iloc[-11]), float(df["resident_population"].iloc[-1]), 10)
    base_gdp = float(df["real_gdp_million_2017_usd"].iloc[-1])
    base_pop = float(df["resident_population"].iloc[-1])
    recent_temp = float(df["avg_temp_f"].tail(5).mean())
    recent_humidity = float(df["avg_humidity"].tail(5).mean())

    future_rows = []
    for year in range(FORECAST_START_YEAR, FORECAST_END_YEAR + 1):
        steps = year - last_year
        future_rows.append(
            {
                "year": year,
                "real_gdp_million_2017_usd": project_value(base_gdp, gdp_cagr, steps),
                "resident_population": project_value(base_pop, pop_cagr, steps),
                "avg_temp_f": recent_temp,
                "avg_humidity": recent_humidity,
            }
        )

    future_df = pd.DataFrame(future_rows)
    future_df["predicted_total_energy_billion_btu"] = model.predict(future_df[FEATURE_COLS])
    return future_df, metrics