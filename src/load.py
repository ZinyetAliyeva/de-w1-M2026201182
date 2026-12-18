"""Persist compact benchmark evidence without committing generated data."""
from pathlib import Path
import csv
import json


def save_results(evidence, results):
    path = Path(evidence)
    path.mkdir(parents=True, exist_ok=True)
    target = path / "benchmark.json"
    temporary = target.with_suffix(".tmp")
    temporary.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(target)
    with (path / "city_summary.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["city", "completed_orders", "total_cents", "average_azn"])
        for city, (n, total) in sorted(results["totals"].items()):
            writer.writerow([city, n, total, f"{total / n / 100:.2f}"])
