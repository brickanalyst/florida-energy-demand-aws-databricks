import csv
import io
import json
import os

import boto3

from aws_lambda.s3_events import parse_s3_records
from src.validation import validate_weather_row

s3_client = boto3.client("s3")

CLEAN_PREFIX = os.environ.get("CLEAN_PREFIX", "clean/")
QUARANTINE_PREFIX = os.environ.get("QUARANTINE_PREFIX", "quarantine/")


def _write_json(bucket: str, key: str, payload: list[dict]) -> None:
    s3_client.put_object(
        Bucket=bucket,
        Key=key,
        Body=json.dumps(payload, indent=2).encode("utf-8"),
        ContentType="application/json",
    )


def lambda_handler(event: dict, context=None) -> dict:
    """Validate incoming CSV files uploaded to S3 raw/ and route to clean/ or quarantine/."""
    summary = {"processed_files": 0, "valid_rows": 0, "invalid_rows": 0}

    for item in parse_s3_records(event):
        bucket = item["bucket"]
        key = item["key"]
        filename = key.rsplit("/", 1)[-1].rsplit(".", 1)[0]

        response = s3_client.get_object(Bucket=bucket, Key=key)
        content = response["Body"].read().decode("utf-8")
        reader = csv.DictReader(io.StringIO(content))

        valid_rows = []
        invalid_rows = []

        for row in reader:
            clean_row, error = validate_weather_row(row)
            if error is None and clean_row is not None:
                valid_rows.append(clean_row)
            else:
                invalid_rows.append({"raw_row": row, "error": error})

        if valid_rows:
            _write_json(bucket, f"{CLEAN_PREFIX}{filename}.json", valid_rows)
        if invalid_rows:
            _write_json(bucket, f"{QUARANTINE_PREFIX}{filename}_errors.json", invalid_rows)

        summary["processed_files"] += 1
        summary["valid_rows"] += len(valid_rows)
        summary["invalid_rows"] += len(invalid_rows)

    print(json.dumps({"event": "lambda_validation_summary", **summary}))
    return {"statusCode": 200, "body": json.dumps(summary)}