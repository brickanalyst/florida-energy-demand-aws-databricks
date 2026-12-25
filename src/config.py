from pathlib import Path

# Local paths (relative to repo root)
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

EIA_FILE = RAW_DATA_DIR / "use_tot_realgdp.xlsx"
POPULATION_FILE = RAW_DATA_DIR / "apportionment.csv"
WEATHER_FILE = RAW_DATA_DIR / "florida_weather_annual.xlsx"

# AWS settings (keep S3 and Lambda in the same region)
AWS_REGION = "us-east-2"
S3_BUCKET = "florida-energy-pipeline-yourname"  # update after creating bucket
S3_RAW_PREFIX = "raw/"
S3_CLEAN_PREFIX = "clean/"
S3_QUARANTINE_PREFIX = "quarantine/"

# Databricks Unity Catalog targets
CATALOG_NAME = "workspace"
SCHEMA_NAME = "florida_energy"
BRONZE_TABLE = f"{CATALOG_NAME}.{SCHEMA_NAME}.bronze_raw"
SILVER_TABLE = f"{CATALOG_NAME}.{SCHEMA_NAME}.silver_florida_annual"
GOLD_TABLE = f"{CATALOG_NAME}.{SCHEMA_NAME}.gold_florida_features"
FORECAST_TABLE = f"{CATALOG_NAME}.{SCHEMA_NAME}.gold_florida_forecast"

# Modeling window
TARGET_STATE_ABBR = "FL"
TARGET_STATE_NAME = "Florida"
START_YEAR = 1997
END_YEAR = 2024
FORECAST_START_YEAR = 2025
FORECAST_END_YEAR = 2030