import tempfile
import unittest
from pathlib import Path
from analysis import load_data, compare, ROOT


class TourismTests(unittest.TestCase):
    def test_source_totals_and_yoy_units(self):
        rows = load_data(ROOT / "data/tourism.csv")
        self.assertEqual(rows[0]["total_employees"], 944299)
        self.assertEqual(rows[-1]["total_employees"], 983253)
        changes = compare(rows[-1], rows[0])
        self.assertAlmostEqual(changes["hotel_occupancy_change_pp"], 2.1)
        self.assertAlmostEqual(changes["apartment_occupancy_change_pp"], -3.8)
        self.assertEqual(changes["employment_change"], 38954)

    def test_duplicate_quarter_rejected(self):
        source = (ROOT / "data/tourism.csv").read_text()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            path.write_text(source + source.splitlines()[1] + "\n")
            with self.assertRaises(ValueError):
                load_data(path)

    def test_zero_baseline_rejected(self):
        rows = load_data(ROOT / "data/tourism.csv")
        rows[0]["total_employees"] = 0
        with self.assertRaises(ValueError):
            compare(rows[-1], rows[0])


if __name__ == "__main__":
    unittest.main()
