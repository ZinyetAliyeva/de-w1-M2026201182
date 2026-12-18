"""Create reproducible synthetic orders without collecting personal data."""
from datetime import date, timedelta
from pathlib import Path
import csv
import json
import random

STUDENT_ID = "M2026201182"
SEED = 2026201182
CITIES = ("Bakı", "Gəncə", "Sumqayıt", "Şəki", "Lənkəran", "Naxçıvan")
CUSTOMERS = ("Aysel", "Əli", "Leyla", "Rəşad", "Nərmin")
FIELDS = ("order_id", "customer", "city", "amount_cents", "order_date", "status")
DAYS = [(date(2026, 11, 1) + timedelta(days=i)).isoformat() for i in range(30)]


def orders(count):
    """Yield one row at a time; all values are simulated."""
    if count < 1:
        raise ValueError("count must be positive")
    rng = random.Random(SEED)
    for order_id in range(1, count + 1):
        yield (order_id, rng.choice(CUSTOMERS), rng.choice(CITIES),
               rng.randrange(200, 200_001), rng.choice(DAYS),
               "completed" if rng.randrange(10) < 8 else "cancelled")


def generate_raw(root, count):
    folder = Path(root) / "raw"
    folder.mkdir(parents=True, exist_ok=True)
    raw = folder / f"orders_{count}.csv"
    metadata = raw.with_suffix(".meta.json")
    expected = {"student_id": STUDENT_ID, "seed": SEED, "rows": count, "schema": list(FIELDS)}
    if raw.exists() or metadata.exists():
        if not raw.is_file() or not metadata.is_file() or json.loads(metadata.read_text(encoding="utf-8")) != expected:
            raise RuntimeError(f"Existing raw data could not be verified: {raw}. Use a new directory.")
        return raw
    temporary = raw.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        writer.writerows(orders(count))
    temporary.replace(raw)
    metadata.write_text(json.dumps(expected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return raw
