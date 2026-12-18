"""Eyni sətirlər üçün CSV, JSONL, Snappy və ZSTD formatlarının benchmarkı."""
import statistics
from pathlib import Path
from time import perf_counter

def average(action):
    times = []
    for _ in range(3):
        start = perf_counter()
        action()
        times.append(perf_counter() - start)
    return statistics.mean(times), times

def benchmark(source, directory):
    import pandas as pd
    import pyarrow as pa
    import pyarrow.csv as pc
    import pyarrow.json as pj
    import pyarrow.parquet as pq
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(source, dtype={"amount": "string"})
    data = raw.copy()
    data["amount"] = pd.to_numeric(raw.amount.str.replace(",", ".", regex=False), errors="coerce")
    table = pa.Table.from_pandas(data, preserve_index=False)
    csv_path = directory / "sales.csv"
    json_path = directory / "sales.jsonl"
    snappy = directory / "sales_snappy.parquet"
    zstd = directory / "sales_zstd.parquet"
    # CSV baseline preserves original decimal-comma strings. The amount is normalized
    # to a numeric type in the other formats, retaining every row.
    csv_opts = pc.ConvertOptions(column_types={"amount": pa.string()})
    csv_amount = pc.ConvertOptions(include_columns=["amount"], column_types={"amount": pa.string()})
    json_amount = pj.ParseOptions(explicit_schema=pa.schema([("amount", pa.float64())]),
                                  unexpected_field_behavior="ignore")
    jobs = [
        ("CSV", csv_path, lambda: raw.to_csv(csv_path, index=False),
         lambda: pc.read_csv(csv_path, convert_options=csv_opts),
         lambda: pc.read_csv(csv_path, convert_options=csv_amount)),
        ("JSON Lines", json_path, lambda: data.to_json(json_path, orient="records", lines=True, force_ascii=False),
         lambda: pj.read_json(json_path),
         lambda: pj.read_json(json_path, parse_options=json_amount)),
        ("Parquet snappy", snappy, lambda: pq.write_table(table, snappy, compression="snappy"),
         lambda: pq.read_table(snappy), lambda: pq.read_table(snappy, columns=["amount"])),
        ("Parquet zstd", zstd, lambda: pq.write_table(table, zstd, compression="zstd"),
         lambda: pq.read_table(zstd), lambda: pq.read_table(zstd, columns=["amount"])),
    ]
    output = []
    for name, path, write, read, read_amount in jobs:
        wt, ws = average(write)
        rt, rs = average(read)
        at, ats = average(read_amount)
        assert read().num_rows == len(raw)
        assert read_amount().num_rows == len(raw)
        output.append(dict(format=name, bytes=path.stat().st_size, write_s=wt,
                           read_s=rt, amount_s=at, write_trials=ws, read_trials=rs, amount_trials=ats))
        print(name, output[-1], flush=True)
    meta = {}
    for name, path in [("snappy", snappy), ("zstd", zstd)]:
        m = pq.ParquetFile(path).metadata
        meta[name] = dict(rows=m.num_rows, row_groups=m.num_row_groups,
                          compression=m.row_group(0).column(0).compression)
    return output, meta
