from pyspark.sql import SparkSession
import pandas as pd

from src.config import CATALOG_NAME, SCHEMA_NAME


def ensure_schema(spark: SparkSession) -> None:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG_NAME}.{SCHEMA_NAME}")


def write_delta_table(spark: SparkSession, pdf: pd.DataFrame, table_name: str, mode: str = "overwrite") -> None:
    """Write a Pandas DataFrame to a Databricks Unity Catalog Delta table."""
    ensure_schema(spark)
    sdf = spark.createDataFrame(pdf)
    sdf.write.format("delta").mode(mode).option("overwriteSchema", "true").saveAsTable(table_name)