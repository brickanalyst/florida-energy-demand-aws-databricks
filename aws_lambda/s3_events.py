from urllib.parse import unquote_plus


def parse_s3_records(event: dict) -> list[dict[str, str]]:
    """Extract bucket and URL-decoded object key from an S3 ObjectCreated event."""
    records = []
    for record in event.get("Records", []):
        s3_info = record.get("s3", {})
        bucket = s3_info.get("bucket", {}).get("name")
        raw_key = s3_info.get("object", {}).get("key")
        if bucket and raw_key:
            records.append(
                {
                    "bucket": bucket,
                    "key": unquote_plus(raw_key),
                }
            )
    return records