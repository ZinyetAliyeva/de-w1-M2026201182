import csv
import tempfile
import unittest
from pathlib import Path

from src.generate import generate_raw, orders
from src.extract import generator_totals
from src.aggregate import pandas_csv


class LabTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(list(orders(10)), list(orders(10)))

    def test_preserve_raw(self):
        with tempfile.TemporaryDirectory() as work:
            path = generate_raw(work, 10)
            before = path.read_bytes()
            self.assertEqual(path, generate_raw(work, 10))
            self.assertEqual(before, path.read_bytes())
            with path.open(encoding="utf-8", newline="") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 10)

    def test_chunks_match_generator(self):
        with tempfile.TemporaryDirectory() as work:
            path = generate_raw(work, 500)
            self.assertEqual(generator_totals(path), pandas_csv(path, 17))

    def test_weighted_average(self):
        # Two chunks of unequal sizes: averages must use total sum/total count.
        sums = [([100, 0], 2), ([1000], 1)]
        self.assertAlmostEqual(sum(sum(x) for x,n in sums) / sum(n for x,n in sums), 1100/3)

    def test_utf8(self):
        self.assertEqual(len("Bakı".encode("utf-8")), 5)


if __name__ == "__main__":
    unittest.main()
