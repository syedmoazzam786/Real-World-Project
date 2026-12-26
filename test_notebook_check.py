import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from notebook_check import inspect_notebook, main


class NotebookTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.path = self.root / "example.ipynb"

    def scan(self, *sources):
        cells = [{"cell_type": "code", "source": s} for s in sources]
        self.path.write_text(json.dumps({"cells": cells}), encoding="utf-8")
        return inspect_notebook(self.path)

    def test_imports(self):
        row = self.scan(["import os, pandas as pd\n", "from sklearn.model_selection import KFold"])
        self.assertEqual(row["imports"], ["pandas", "sklearn"])

    def test_magic(self):
        row = self.scan("!pip install pandas\n%matplotlib inline\nimport pandas",
                        "%%bash\nexit", "import ???")
        self.assertEqual(row["skipped_cells"], [2, 3])
        self.assertEqual(row["imports"], ["pandas"])

    def test_paths(self):
        row = self.scan(r"pd.read_csv(r'C:\data\one.csv')",
                        "pd.read_excel(io='https://example.org/two.xlsx?x=1')",
                        "pd.read_json(filename)")
        self.assertEqual(row["data_files"], ["one.csv", "two.xlsx"])
        self.assertEqual(row["dynamic_reads"], 1)

    def test_no_execution(self):
        marker = self.root / "marker"
        self.scan(f"open({str(marker)!r}, 'w').close()")
        self.assertFalse(marker.exists())

    def test_invalid(self):
        with self.assertRaises(ValueError):
            self.scan([None])
        self.path.write_text("{}", encoding="utf-8")
        with redirect_stderr(io.StringIO()):
            self.assertEqual(main([str(self.path)]), 2)

    def test_empty(self):
        with redirect_stderr(io.StringIO()):
            self.assertEqual(main([str(self.root)]), 2)

    def test_directory_json(self):
        expected = self.scan("import numpy")
        with redirect_stdout(io.StringIO()) as output:
            self.assertEqual(main([str(self.root), "--json"]), 0)
        self.assertEqual(json.loads(output.getvalue()), [expected])
