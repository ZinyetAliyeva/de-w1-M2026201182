"""Streaming generator: only one CSV row is required at a time."""
from pathlib import Path
import csv


def read_rows(path):
    with Path(path).open(encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream)


def completed_rows(rows):
    for row in rows:
        if row["status"] == "completed":
            yield row


def generator_totals(path):
    totals = {}
    for row in completed_rows(read_rows(path)):
        city = row["city"]
        amount = int(row["amount_cents"])
        stats = totals.setdefault(city, [0, 0])
        stats[0] += 1
        stats[1] += amount
    return totals
