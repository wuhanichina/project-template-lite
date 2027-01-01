import tempfile
import unittest
from pathlib import Path

from src.core import digest, injections, verify


class InjectionTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "input.csv"
        self.source.write_text("bus_id,generation_mw,demand_mw\n1,3,1\n7,0,4\n")
        self.sha = digest(self.source)
        self.expected = injections(self.source)

    def check(self, body):
        (self.folder / "output.csv").write_text("run_id,bus_id,injection_mw\n" + body)
        return verify(self.folder, "r1", self.sha, self.expected)

    def test_reordered(self):
        self.assertEqual(self.expected, {1: 2, 7: -4})
        self.check("r1,7,-4\nr1,1,2\n")

    def test_verified_output_preserves_solver_values(self):
        result = self.check("r1,7,-4\nr1,1,2.0000000005")
        self.assertEqual(list(result.items()), [(1, 2.0000000005), (7, -4)])

    def test_mismatch(self):
        for body in ("r1\nr1,7,-4", "r2,1,2\nr2,7,-4", "r1,1,-4\nr1,7,2", "r1,1,2\nr1,1,2",
                     "r1,1,2", "r1,1,nan\nr1,7,-4"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.check(body)

    def test_changed_input(self):
        self.source.write_text("bus_id,generation_mw,demand_mw\n1,4,1\n7,0,4\n")
        with self.assertRaises(ValueError):
            self.check("r1,7,-4\nr1,1,2\n")
