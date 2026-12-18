"""Run the Week 1 experiment with identical aggregates and measured evidence."""
from pathlib import Path
import argparse
import json
import platform
import subprocess
import sys

from src.generate import generate_raw, STUDENT_ID, SEED
from src.transform import convert_formats
from src.load import save_results


def worker(method, path, chunk_size):
    execution = subprocess.run(
        [sys.executable, "-m", "src.benchmark_worker", method, str(path), str(chunk_size)],
        capture_output=True, text=True, encoding="utf-8", check=True
    )
    return json.loads(execution.stdout)


def run(rows, chunk_size, data, evidence):
    raw = generate_raw(data, rows)
    formats, converted = convert_formats(raw, data, chunk_size)
    assert converted == rows, f"Expected {rows}, converted {converted}"
    plan = [("generator_csv", formats["csv"]), ("pandas_chunk_csv", formats["csv"]),
            ("duckdb_csv", formats["csv"]), ("pandas_chunk_jsonl", formats["jsonl"]),
            ("parquet_batches", formats["parquet"])]
    results = [worker(method, path, chunk_size) for method, path in plan]
    expected = results[0]["totals"]
    for result in results:
        if result["totals"] != expected:
            raise AssertionError(f"Different aggregates: {result['method']}")
    payload = {"student_id": STUDENT_ID, "seed": SEED, "rows": rows,
               "chunk_size": chunk_size, "python": platform.python_version(),
               "platform": platform.platform(),
               "sizes_bytes": {name: path.stat().st_size for name, path in formats.items()},
               "methods": [{k: v for k, v in r.items() if k != "totals"} for r in results],
               "totals": expected, "same_result": True}
    save_results(evidence, payload)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=1_000_000)
    parser.add_argument("--chunk-size", type=int, default=50_000)
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--evidence", type=Path, default=Path("evidence"))
    args = parser.parse_args()
    run(args.rows, args.chunk_size, args.data, args.evidence)
