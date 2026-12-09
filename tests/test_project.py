import csv
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from split_data import SYMBOLS


ROOT = Path(__file__).resolve().parents[1]
HEADER = ("time", "open", "high", "low", "close", "volume")
SESSIONS = {
    "in_sample": ("2023-09-01T09:15:00+05:30", "2025-04-30T18:29:00+00:00"),
    "out_of_sample": ("2025-04-30T18:30:00+00:00", "2026-02-28T18:29:00+00:00"),
    "holdout": ("2026-02-28T18:30:00+00:00", "2026-03-02T09:15:00+05:30"),
}


class SplitterTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.folder = Path(workspace.name)
        self.script = Path(shutil.copyfile(ROOT / "split_data.py", self.folder / "split_data.py"))
        for symbol in SYMBOLS:
            self.write_export(symbol, [stamp for dates in SESSIONS.values() for stamp in dates])

    def write_export(self, symbol, stamps):
        with (self.folder / f"NSE_{symbol}, 15.csv").open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow((*HEADER[:-1], "Volume", "Volume MA"))
            writer.writerows((stamp, 100, 110, 90, 105, 50, 20) for stamp in stamps)

    def run_splitter(self):
        return subprocess.run([sys.executable, str(self.script)], capture_output=True, text=True, timeout=30)

    def test_partitions_in_exchange_local_time_and_ignores_daily_index_export(self):
        (self.folder / "NSE_CNX500, 1D.csv").write_text("time,close\n", encoding="utf-8")
        result = self.run_splitter()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, times in SESSIONS.items():
            paths = list((self.folder / "data" / name).glob("*.csv"))
            self.assertEqual({path.name for path in paths}, {f"NSE_{s}, 15.csv" for s in SYMBOLS})
            for path in paths:
                with path.open(newline="", encoding="utf-8") as file:
                    rows = list(csv.reader(file))
                self.assertEqual(tuple(rows[0]), HEADER)
                self.assertEqual(tuple(row[0] for row in rows[1:]), times)
                self.assertTrue(all(row[1:] == ["100", "110", "90", "105", "50"] for row in rows[1:]))

        rerun = self.run_splitter()
        self.assertNotEqual(rerun.returncode, 0)
        self.assertIn("Destination already exists", rerun.stderr)

    def test_missing_stock_leaves_no_output(self):
        (self.folder / "NSE_HAL, 15.csv").unlink()
        result = self.run_splitter()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing symbols: ['HAL']", result.stderr)
        self.assertFalse((self.folder / "data").exists())

    def test_invalid_timestamp_leaves_no_partial_output(self):
        self.write_export("HAL", ["2024-01-01T09:15:00"])
        result = self.run_splitter()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing time zone", result.stderr)
        self.assertFalse((self.folder / "data").exists())
        self.assertFalse(list(self.folder.glob(".split-*")))


class ReadmeTests(unittest.TestCase):
    def test_every_chart_is_embedded_and_is_a_png(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"!\[[^\]]*\]\((charts/[^)]+)\)", readme)
        charts = {path.relative_to(ROOT).as_posix() for path in (ROOT / "charts").glob("*.png")}
        self.assertTrue(links)
        self.assertEqual(len(links), len(set(links)))
        self.assertEqual(set(links), charts)
        for link in links:
            with (ROOT / link).open("rb") as chart:
                self.assertEqual(chart.read(8), b"\x89PNG\r\n\x1a\n", link)
