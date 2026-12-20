import tempfile
import unittest
from pathlib import Path
from equation_solver.storage import clear_history, fetch_history, save_equation


class StorageTests(unittest.TestCase):
    def test_round_trip_and_clear(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / "test.db"
            save_equation(kind="linear", a=1, b=2, c=None, equation="x + 2 = 0",
                          result="x = -2", db_path=db)
            rows = fetch_history(db_path=db)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["result"], "x = -2")
            self.assertEqual(clear_history(db), 1)
            self.assertEqual(fetch_history(db_path=db), [])


if __name__ == "__main__":
    unittest.main()
