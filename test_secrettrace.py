import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import secrettrace as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertTrue(gate.ship(folder, "renews in March")["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            result = gate.ship(folder, "key sk-live")
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())
            self.assertFalse((Path(folder) / "trace.txt").exists())


if __name__ == "__main__":
    unittest.main()
