"""Compare equal count/sum calculations across chunk, JSONL, Parquet and SQL."""
from src.extract import generator_totals

COLUMNS = ["city", "amount_cents", "status"]


def add_frame(totals, frame):
    complete = frame.loc[frame["status"] == "completed"]
    for city, group in complete.groupby("city"):
        stats = totals.setdefault(str(city), [0, 0])
        stats[0] += len(group)
        stats[1] += int(group["amount_cents"].sum())
    return totals


def pandas_csv(path, chunk_size):
    import pandas as pd
    totals = {}
    for chunk in pd.read_csv(path, usecols=COLUMNS, encoding="utf-8", chunksize=chunk_size,
                             dtype={"city": "string", "status": "string", "amount_cents": "int64"}):
        add_frame(totals, chunk)
    return totals


def pandas_jsonl(path, chunk_size):
    import pandas as pd
    totals = {}
    for chunk in pd.read_json(path, lines=True, chunksize=chunk_size, convert_dates=False):
        add_frame(totals, chunk)
    return totals


def parquet_batches(path, chunk_size):
    import pyarrow.parquet as pq
    totals = {}
    for batch in pq.ParquetFile(path).iter_batches(batch_size=chunk_size, columns=COLUMNS):
        add_frame(totals, batch.to_pandas())
    return totals


def duckdb_csv(path):
    import duckdb
    with duckdb.connect(":memory:") as conn:
        rows = conn.execute("""
            SELECT city, COUNT(*) AS n, SUM(amount_cents)::BIGINT AS amount
            FROM read_csv_auto(?) WHERE status = 'completed' GROUP BY city
        """, [str(path)]).fetchall()
    return {city: [int(n), int(amount)] for city, n, amount in rows}


METHODS = {
    "generator_csv": lambda path, batch: generator_totals(path),
    "pandas_chunk_csv": pandas_csv,
    "duckdb_csv": lambda path, batch: duckdb_csv(path),
    "pandas_chunk_jsonl": pandas_jsonl,
    "parquet_batches": parquet_batches,
}
