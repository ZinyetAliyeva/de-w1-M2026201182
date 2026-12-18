"""Müəllimin fərdi datası üçün təkrar icra olunan tam laboratoriya."""
import csv
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from time import sleep
import psutil
from src.lab1_formats import benchmark

ID = "M2026201182"
NUMERIC_ID = ID[1:]
ROOT = Path(__file__).resolve().parents[1]

def measure(method, source):
    proc = subprocess.Popen([sys.executable, "-m", "src.lab1_worker", method, str(source)],
                            stdout=subprocess.PIPE, text=True)
    monitor = psutil.Process(proc.pid)
    peak = 0
    while proc.poll() is None:
        try:
            peak = max(peak, monitor.memory_info().rss)
        except psutil.NoSuchProcess:
            pass
        sleep(0.01)
    stdout, _ = proc.communicate()
    if proc.returncode:
        raise RuntimeError(f"{method} failed: {proc.returncode}")
    result = json.loads(stdout)
    result["peak_rss_bytes"] = peak
    return result

def main():
    os.chdir(ROOT)
    evidence = ROOT / "evidence"
    evidence.mkdir(exist_ok=True)
    source = ROOT / f"sales_{NUMERIC_ID}.csv"
    if not source.exists():
        subprocess.run([sys.executable, "gen_w1.py", NUMERIC_ID], check=True)
    methods = {}
    for name in ("generator", "pandas", "duckdb", "trace"):
        methods[name] = measure(name, source)
        print(name, {k:v for k,v in methods[name].items() if k != "totals"}, flush=True)
    totals = methods["generator"]["totals"]
    assert totals == methods["pandas"]["totals"] == methods["duckdb"]["totals"]
    formats, metadata = benchmark(source, ROOT / "data" / "processed")
    payload = dict(student_id=ID, python=platform.python_version(), platform=platform.platform(),
                   bytes=source.stat().st_size, stats=methods["generator"]["stats"],
                   methods={key: {k: v for k, v in result.items() if k != "totals"}
                            for key, result in methods.items()},
                   formats=formats, parquet_metadata=metadata, all_equal=True,
                   total_cents=sum(x[2] for x in totals), groups=len(totals))
    (evidence/"lab1_metrics.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    with (evidence/"category_store_totals.csv").open("w", encoding="utf-8", newline="") as fp:
        writer = csv.writer(fp)
        writer.writerow(["category", "store", "amount_cents"])
        writer.writerows(totals)
    print("PASS: 3 aqreqasiya eynidir;", len(totals), "qrup")
    print("Parquet metadata:", metadata)

if __name__ == "__main__":
    main()
