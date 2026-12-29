import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from bench.bench import Bench


class TestExcludedApps(unittest.TestCase):
	def test_excluded_apps(self):
		with TemporaryDirectory() as directory:
			sites = Path(directory) / "sites"
			sites.mkdir()
			bench = Bench(directory)
			excluded = sites / "excluded_apps.txt"

			self.assertEqual(bench.excluded_apps, [])

			for contents, expected in (
				("", []),
				("erpnext\nfrappe\n", ["erpnext", "frappe"]),
				("erp next\n  hrms  \n\t\nmy _app\nfrappe\n", ["erpnext", "hrms", "my_app", "frappe"]),
			):
				with self.subTest(contents=contents):
					excluded.write_text(contents)
					self.assertEqual(bench.excluded_apps, expected)
