"""Convert CSV chunks to JSON Lines and typed, compressed Parquet."""
from pathlib import Path

from src.generate import FIELDS

DTYPES = {"order_id": "int64", "customer": "string", "city": "string",
          "amount_cents": "int64", "order_date": "string", "status": "string"}


def convert_formats(raw, root, chunk_size):
    import pandas as pd
    import pyarrow as pa
    import pyarrow.parquet as pq

    if chunk_size < 1:
        raise ValueError("chunk_size must be positive")
    destination = Path(root) / "processed"
    destination.mkdir(parents=True, exist_ok=True)
    jsonl = destination / (raw.stem + ".jsonl")
    parquet = destination / (raw.stem + ".parquet")
    jsonl_temp = jsonl.with_suffix(".jsonl.tmp")
    parquet_temp = parquet.with_suffix(".parquet.tmp")
    schema = pa.schema([
        ("order_id", pa.int64()), ("customer", pa.string()), ("city", pa.string()),
        ("amount_cents", pa.int64()), ("order_date", pa.date32()), ("status", pa.string())
    ])
    rows = 0
    with jsonl_temp.open("w", encoding="utf-8") as json_sink, pq.ParquetWriter(parquet_temp, schema, compression="zstd") as writer:
        for chunk in pd.read_csv(raw, dtype=DTYPES, chunksize=chunk_size, encoding="utf-8"):
            if tuple(chunk.columns) != FIELDS:
                raise ValueError("Unexpected columns")
            if chunk.isna().any().any() or not chunk["status"].isin(["completed", "cancelled"]).all():
                raise ValueError("Missing value or invalid status")
            if (chunk["amount_cents"] < 0).any():
                raise ValueError("Negative order amount")
            chunk.to_json(json_sink, orient="records", lines=True, force_ascii=False)
            typed = chunk.copy()
            typed["order_date"] = pd.to_datetime(typed["order_date"], format="%Y-%m-%d").dt.date
            writer.write_table(pa.Table.from_pandas(typed, schema=schema, preserve_index=False))
            rows += len(chunk)
    jsonl_temp.replace(jsonl)
    parquet_temp.replace(parquet)
    return {"csv": raw, "jsonl": jsonl, "parquet": parquet}, rows
