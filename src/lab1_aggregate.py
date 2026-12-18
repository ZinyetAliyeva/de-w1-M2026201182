"""Fərdi satış faylının üç üsulla eyni, qəpik dəqiqliyində aqreqasiyası."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

def rows(path):
    """CSV sitatlarını anlayan, hər çağırışda yalnız bir sətir verən generator."""
    with Path(path).open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)

def to_cents(raw):
    """Onluq vergülü nöqtəyə çevirir; düzgün olmayan dəyər səhv verir."""
    return int(Decimal(raw.replace(",", ".")) * 100)

def generator_aggregate(path):
    totals = defaultdict(int)
    count = repaired = rejected = repaired_cents = 0
    for row in rows(path):
        count += 1
        raw = row["amount"]
        try:
            cents = to_cents(raw)
        except (ValueError, ArithmeticError):
            rejected += 1
            continue
        if "," in raw:
            repaired += 1
            repaired_cents += cents
        totals[row["category"], row["store"]] += cents
    return dict(totals), dict(rows=count, repaired=repaired, rejected=rejected,
                             repaired_cents=repaired_cents)

def pandas_aggregate(path, chunksize=50_000):
    import pandas as pd
    totals = defaultdict(int)
    for chunk in pd.read_csv(path, dtype={"amount": "string"}, chunksize=chunksize,
                             usecols=["category", "store", "amount"]):
        amount = pd.to_numeric(chunk.amount.str.replace(",", ".", regex=False), errors="coerce")
        chunk = chunk.assign(cents=(amount * 100).round().astype("Int64")).dropna(subset=["cents"])
        for key, value in chunk.groupby(["category", "store"])["cents"].sum().items():
            totals[key] += int(value)
    return dict(totals)

def duckdb_aggregate(path):
    import duckdb
    with duckdb.connect() as con:
        data = con.execute("""
          WITH cleaned AS (
            SELECT category, store,
                   TRY_CAST(REPLACE(amount, ',', '.') AS DECIMAL(18,2)) AS amount
            FROM read_csv(?, header=true, all_varchar=true)
          )
          SELECT category, store, CAST(SUM(amount * 100) AS BIGINT)
          FROM cleaned WHERE amount IS NOT NULL
          GROUP BY category, store
        """, [str(path)]).fetchall()
    return {(category, store): cents for category, store, cents in data}
