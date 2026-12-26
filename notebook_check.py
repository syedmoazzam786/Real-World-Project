"""Inspect Python notebook dependencies without executing notebook code."""
import argparse
import ast
import json
from pathlib import Path
import re
import sys


def inspect_notebook(path):
    notebook = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(notebook, dict) or not isinstance(notebook.get("cells"), list):
        raise ValueError("expected a notebook with cells")
    imports, inputs, skipped = set(), set(), []
    dynamic = 0
    code_cells = 0
    for number, cell in enumerate(notebook["cells"], 1):
        if not isinstance(cell, dict) or cell.get("cell_type") not in ("code", "markdown", "raw"):
            raise ValueError(f"invalid cell {number}")
        if cell["cell_type"] != "code":
            continue
        code_cells += 1
        source = cell.get("source")
        if isinstance(source, list) and all(isinstance(s, str) for s in source):
            source = "".join(source)
        if not isinstance(source, str):
            raise ValueError(f"invalid source in cell {number}")
        if source.lstrip().startswith("%%"):
            skipped.append(number)
            continue
        # Ignore standalone shell commands and IPython line magics.
        cleaned = re.sub(r"(?m)^[ \t]*[!%].*$", "", source)
        try:
            tree = ast.parse(cleaned)
        except (SyntaxError, ValueError, RecursionError):
            skipped.append(number)
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
                imports.add(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                name = getattr(node.func, "attr", getattr(node.func, "id", None))
                if name not in {"read_csv", "read_excel", "read_json", "read_parquet"}:
                    continue
                arg = node.args[0] if node.args else next(
                    (k.value for k in node.keywords if k.arg in
                     {"filepath_or_buffer", "io", "path_or_buf", "path"}), None)
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    # Report only file names. Never open a path taken from notebook code.
                    clean = re.split(r"[?#]", arg.value)[0].replace(chr(92), "/")
                    inputs.add(clean.rsplit("/", 1)[-1] or "(directory)")
                else:
                    dynamic += 1
    return {"notebook": path.name, "code_cells": code_cells,
            "imports": sorted(imports - sys.stdlib_module_names),
            "data_files": sorted(inputs), "dynamic_reads": dynamic,
            "skipped_cells": skipped}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--json", action="store_true", help="emit a JSON array")
    args = parser.parse_args(argv)
    paths = sorted(args.path.glob("*.ipynb")) if args.path.is_dir() else [args.path]
    if not paths:
        print("No notebooks found", file=sys.stderr)
        return 2
    results = []
    for path in paths:
        try:
            results.append(inspect_notebook(path))
        except (OSError, ValueError, RecursionError) as exc:
            print(f"{path.name}: {exc}", file=sys.stderr)
            return 2
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for row in results:
            print(f"{row['notebook']} ({row['code_cells']} code cells)")
            for key in ("imports", "data_files", "dynamic_reads", "skipped_cells"):
                print(f"  {key}: {json.dumps(row[key])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
