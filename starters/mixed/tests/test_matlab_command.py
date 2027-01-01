import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from src.solve import matlab_command


class MatlabLauncherTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.apps = Path(temp.name).resolve() / "应用 目录"
        self.launchers = {}
        for release in ("2024b", "2025a", "2026b", "2027a_beta"):
            path = self.apps / f"MATLAB_R{release}.app" / "bin" / "matlab"
            path.parent.mkdir(parents=True)
            path.touch(mode=0o755)
            self.launchers[release] = str(path)

    @patch.dict(os.environ, {"MATLAB_BIN": ""})
    @patch("src.solve.shutil.which", return_value=None)
    def test_mac_bundle(self, _which):
        with patch("src.solve.sys.platform", "darwin"):
            self.assertEqual(matlab_command(self.apps), self.launchers["2026b"])
            with self.assertRaises(FileNotFoundError):
                matlab_command(self.apps / "missing")
        with patch("src.solve.sys.platform", "linux"), self.assertRaises(FileNotFoundError):
            matlab_command(self.apps)

    @patch.dict(os.environ, {"MATLAB_BIN": ""})
    def test_explicit_path_has_priority(self):
        with patch("src.solve.shutil.which", return_value=self.launchers["2026b"]):
            self.assertEqual(matlab_command(self.apps), self.launchers["2026b"])
            os.environ["MATLAB_BIN"] = self.launchers["2025a"]
            self.assertEqual(matlab_command(self.apps), self.launchers["2025a"])
            os.environ["MATLAB_BIN"] = "missing"
            with self.assertRaises(FileNotFoundError):
                matlab_command(self.apps)
