"""Aqreqasiya üsullarını ayrı prosesdə ölçür."""
import argparse
import json
import tracemalloc
from time import perf_counter
from src.lab1_aggregate import generator_aggregate, pandas_aggregate, duckdb_aggregate

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("method", choices=["generator", "pandas", "duckdb", "trace"])
    parser.add_argument("path")
    args = parser.parse_args()
    if args.method == "trace":
        tracemalloc.start()
        result, stats = generator_aggregate(args.path)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(json.dumps({"tracemalloc_peak_bytes": peak}))
        return
    fn = {"generator": generator_aggregate, "pandas": pandas_aggregate, "duckdb": duckdb_aggregate}[args.method]
    start = perf_counter()
    answer = fn(args.path)
    seconds = perf_counter() - start
    result, stats = answer if args.method == "generator" else (answer, {})
    print(json.dumps({"seconds": seconds, "stats": stats,
                      "totals": [[a, b, value] for (a, b), value in sorted(result.items())]}, ensure_ascii=False))

if __name__ == "__main__":
    main()
