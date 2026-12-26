# Florida Energy Demand Forecasting (AWS S3 + Lambda + Databricks)

End-to-end data engineering and machine learning pipeline forecasting Florida's annual total energy consumption (2025–2030) using EIA SEDS energy/GDP data, U.S. Census population data, and Florida annual weather history (1997–2024).

## Architecture

```text
Raw CSV/XLSX Upload
        |
        v
Amazon S3 (raw/ in us-east-2)
        |  ObjectCreated event
        v
AWS Lambda (aws_lambda/lambda_function.py)
  - Pydantic schema validation (src/models.py)
  - Unit normalization (°F, m/s) (src/transformation_rules.py)
        |---> valid rows   --> S3 clean/
        |---> invalid rows --> S3 quarantine/
        |
        v
Databricks (Unity Catalog + Delta Lake)
  - Modular ETL: src/extract.py -> src/transform.py -> src/load.py
  - Forecast:    src/train_forecast.py (Ridge regression, chronological 2020-2024 holdout)