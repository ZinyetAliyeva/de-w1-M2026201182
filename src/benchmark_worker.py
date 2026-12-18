"""Measure one method in a fresh process and sample peak RSS."""
from pathlib import Path
from threading import Event, Thread
from time import perf_counter
import argparse
import json

import psutil
from src.aggregate import METHODS


def measure(method, path, chunk_size):
    process = psutil.Process()
    stop = Event()
    start_memory = process.memory_info().rss
    peak = [start_memory]

    def sample():
        while not stop.wait(0.01):
            peak[0] = max(peak[0], process.memory_info().rss)

    sampler = Thread(target=sample, daemon=True)
    sampler.start()
    start = perf_counter()
    try:
        totals = METHODS[method](Path(path), chunk_size)
        duration = perf_counter() - start
    finally:
        peak[0] = max(peak[0], process.memory_info().rss)
        stop.set()
        sampler.join()
    return {"method": method, "seconds": duration,
            "rss_peak_mib": peak[0] / 1024**2,
            "rss_growth_mib": (peak[0] - start_memory) / 1024**2,
            "totals": totals}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("method", choices=METHODS)
    parser.add_argument("path")
    parser.add_argument("chunk_size", type=int)
    args = parser.parse_args()
    print(json.dumps(measure(args.method, args.path, args.chunk_size), ensure_ascii=False))
