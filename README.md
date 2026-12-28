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
- Unit normalization (°F, m/s, %) (src/transformation_rules.py)
        |---> valid rows   --> S3 clean/
        |---> invalid rows --> S3 quarantine/
        |
        v
Databricks (Unity Catalog + Delta Lake)
- Modular ETL: src/extract.py -> src/transform.py -> src/load.py
- Forecast:    src/train_forecast.py (Ridge regression, chronological 2020-2024 holdout)

## Pipeline Results (Databricks + Unity Catalog)
- **Gold Features Table:** `workspace.florida_energy.gold_florida_features` (28 rows × 14 columns, 1997–2024)
- **Forecast Table:** `workspace.florida_energy.gold_florida_forecast` (2025–2030)
  - 2025 Forecast: `4,524,561` billion BTU
  - 2030 Forecast: `4,837,519` billion BTU
- **Holdout Evaluation (2020–2024):** MAPE `10.18%`, R² `-7.687` (reflecting the 2020 pandemic demand shock and sharp rebound relative to the 1997–2019 training window).

## Execution Proof (Screenshots)

### AWS S3 + Lambda Validation
![AWS S3 Clean JSON Output](docs/images/00_aws_clean_json_output.jpg)
![AWS CloudWatch Log](docs/images/01_aws_cloudwatch_log.png)
![AWS IAM Roles](docs/images/02_aws_iam_roles.png)
![AWS Lambda Trigger](docs/images/03_aws_lambda_trigger.jpg)
![AWS S3 Folders](docs/images/04_aws_folders.png)

### Databricks Unity Catalog & Forecast Output
![Databricks Gold Forecast Table](docs/images/05_databricks_goldlayer_forecast.png)
![Databricks Gold Features Table](docs/images/06_databricks_goldlayer_features.png)
![Databricks Pipeline Notebook](docs/images/07_databricks_pipeline.png)
![Databricks Forecast Output](docs/images/08_databricks_forecast_output.jpg)