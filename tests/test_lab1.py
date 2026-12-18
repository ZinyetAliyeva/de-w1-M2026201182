import tempfile
import unittest
from pathlib import Path
from src.lab1_aggregate import generator_aggregate, pandas_aggregate, duckdb_aggregate

class Lab1Test(unittest.TestCase):
    def test_decimal_comma_and_quoted_store(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"sales.csv"
            path.write_text('id,category,store,amount,sold_at\n'
                            '1,kitab,"Bakı, Nərimanov","2,15",2026-01-01\n'
                            '2,kitab,"Bakı, Nərimanov",3.10,2026-01-01\n'
                            '3,kitab,Şəki,1.23,2026-01-01\n'
                            '4,kitab,Şəki,bad,2026-01-01\n', encoding="utf-8")
            expected = {("kitab", "Bakı, Nərimanov"):525, ("kitab", "Şəki"):123}
            gen, stats = generator_aggregate(path)
            self.assertEqual(gen, expected)
            self.assertEqual(stats, {"rows":4,"repaired":1,"rejected":1,"repaired_cents":215})
            self.assertEqual(pandas_aggregate(path, chunksize=2), expected)
            self.assertEqual(duckdb_aggregate(path), expected)

if __name__ == "__main__":
    unittest.main()
