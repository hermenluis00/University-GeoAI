#!/usr/bin/env python3
"""Check a University-GeoAI lab notebook against this repo's conventions.

Usage:
    python3 check_lab.py <notebook.ipynb> [<notebook2.ipynb> ...]
    python3 check_lab.py --all          # check every Lab_*/Mod*_Lab*.ipynb in the repo root

Exits non-zero if any error-level finding is present (warnings alone exit 0).
"""
import argparse
import glob
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^(Lab_\d+[A-Za-z]?_.+|Mod\d+_Lab\d+[A-Za-z]?_.+)\.ipynb$")
BADGE_RE = re.compile(r'colab\.research\.google\.com/github/([^/]+)/([^/]+)/blob/main/([^"]+\.ipynb)')

SECRET_PATTERNS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key id"),
    (re.compile(r"ghp_[A-Za-z0-9]{36}"), "GitHub personal access token"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key (sk- prefixed)"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{35}"), "Google API key"),
    (re.compile(r"-----BEGIN (RSA |EC )?PRIVATE KEY-----"), "embedded private key"),
    (re.compile(r'"type":\s*"service_account"'), "embedded GCP service-account JSON"),
]


def cell_text(cell: dict) -> str:
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def check_notebook(path: Path) -> list:
    findings = []  # (level, message)
    filename = path.name

    if not NAME_RE.match(filename):
        findings.append((
            "error",
            f"filename '{filename}' doesn't match Lab_<n><letter>_<Description>.ipynb "
            "or Mod<module>_Lab<n><letter>_<Description>.ipynb",
        ))

    try:
        nb = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        findings.append(("error", f"not valid notebook JSON: {e}"))
        return findings

    cells = nb.get("cells", [])
    if not cells:
        findings.append(("error", "notebook has no cells"))
        return findings

    first = cells[0]
    first_src = cell_text(first)
    if first.get("cell_type") != "markdown" or "colab.research.google.com" not in first_src:
        findings.append((
            "error",
            "first cell must be a markdown cell containing the 'Open in Colab' badge",
        ))
    else:
        m = BADGE_RE.search(first_src)
        if not m:
            findings.append(("warn", "could not parse the Colab badge URL to verify it"))
        else:
            owner, repo, badge_filename = m.groups()
            if badge_filename != filename:
                findings.append((
                    "error",
                    f"Colab badge points at '{badge_filename}' but the file is named "
                    f"'{filename}' — badge link and filename must match",
                ))

    has_learning_context = any(
        c.get("cell_type") == "markdown"
        and re.search(r"##?\s*(Aim|Overview|Introduction)\b", cell_text(c), re.IGNORECASE)
        for c in cells
    )
    if not has_learning_context:
        findings.append(("warn", "no 'Aim'/'Overview'/'Introduction' heading found — labs usually open with one"))

    for i, cell in enumerate(cells):
        text = cell_text(cell)
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(text):
                findings.append(("error", f"cell {i} source looks like it contains a {label}"))
        for out in cell.get("outputs", []) or []:
            out_text = json.dumps(out)
            for pattern, label in SECRET_PATTERNS:
                if pattern.search(out_text):
                    findings.append(("error", f"cell {i} output looks like it contains a {label}"))

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("notebooks", nargs="*", help="Notebook file(s) to check")
    parser.add_argument("--all", action="store_true", help="Check every lab notebook in the repo root")
    args = parser.parse_args()

    paths = [Path(p) for p in args.notebooks]
    if args.all:
        paths = [Path(p) for p in sorted(glob.glob("Lab_*.ipynb") + glob.glob("Mod*_Lab*.ipynb"))]

    if not paths:
        parser.error("pass notebook path(s) or --all")

    had_error = False
    for path in paths:
        if not path.exists():
            print(f"{path}: error: file not found")
            had_error = True
            continue
        findings = check_notebook(path)
        if not findings:
            print(f"{path}: OK")
            continue
        for level, message in findings:
            print(f"{path}: {level}: {message}")
            if level == "error":
                had_error = True

    return 1 if had_error else 0


if __name__ == "__main__":
    raise SystemExit(main())
