#!/usr/bin/env python3
"""Scaffold a new University-GeoAI lab notebook following repo conventions.

Usage:
    python3 scaffold_lab.py <filename.ipynb> "<Title>" [--aim "<aim text>"] [--repo owner/name]

Example:
    python3 scaffold_lab.py Lab_10_Time_Series_Analysis_for_Land_Cover_Change.ipynb \\
        "Time Series Analysis for Land Cover Change" \\
        --aim "This lab introduces time series methods for detecting land cover change."
"""
import argparse
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^(Lab_\d+[A-Za-z]?_.+|Mod\d+_Lab\d+[A-Za-z]?_.+)\.ipynb$")

DEFAULT_REPO = "ck1972/University-GeoAI"


def md_cell(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code_cell(text: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.splitlines(keepends=True),
    }


def build_notebook(filename: str, title: str, aim: str, repo: str) -> dict:
    badge = (
        f'<a href="https://colab.research.google.com/github/{repo}/blob/main/{filename}" '
        'target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" '
        'alt="Open In Colab"/></a>'
    )
    cells = [
        md_cell(badge),
        md_cell(f"# {title}\n\n## Aim\n{aim}\n\n## Learning objectives\nBy the end of this lab, participants will be able to:\n- \n- \n"),
        md_cell("## Install required libraries"),
        code_cell(
            "# --------------------------\n"
            "# Install required packages\n"
            "# --------------------------\n"
            "!pip install <package> --quiet\n"
        ),
        md_cell("## Import required libraries"),
        code_cell(
            "# --------------------------\n"
            "# Import required libraries\n"
            "# --------------------------\n"
            "import ee\nimport geopandas as gpd\n"
        ),
        md_cell(
            "## Initialize and authenticate Earth Engine\n"
            "Replace the placeholder project id below with your own Google Cloud project "
            "registered for Earth Engine — do not commit a real project id or credentials."
        ),
        code_cell(
            "# Trigger the authentication flow.\n"
            "ee.Authenticate()\n\n"
            "# Initialize the library.\n"
            "ee.Initialize(project='your-gee-project-id')\n"
        ),
        md_cell("## Key takeaways\n- \n"),
        md_cell("## References\n- \n"),
    ]
    return {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {"display_name": "Python 3", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("filename", help="Target notebook filename, e.g. Lab_10_Foo.ipynb")
    parser.add_argument("title", help="Lab title (used as the H1 heading)")
    parser.add_argument("--aim", default="", help="Short aim/overview paragraph")
    parser.add_argument(
        "--repo",
        default=DEFAULT_REPO,
        help=f"owner/repo used in the Colab badge link (default: {DEFAULT_REPO}, "
        "matching this repo's existing notebooks — swap to your fork's owner/repo if "
        "you intend the badge to open from your fork rather than upstream)",
    )
    args = parser.parse_args()

    filename = args.filename
    if not filename.endswith(".ipynb"):
        filename += ".ipynb"

    if not NAME_RE.match(filename):
        print(
            f"warning: '{filename}' doesn't match the repo naming convention "
            "(Lab_<n><letter>_<Description>.ipynb or Mod<module>_Lab<n><letter>_<Description>.ipynb)",
            file=sys.stderr,
        )

    dest = Path(filename)
    if dest.exists():
        print(f"error: {dest} already exists, refusing to overwrite", file=sys.stderr)
        return 1

    nb = build_notebook(filename, args.title, args.aim, args.repo)
    dest.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"created {dest}")
    print("Next: fill in the Aim/Learning objectives, add lab-specific sections, "
          "and replace the placeholder pip installs / imports / GEE project id.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
