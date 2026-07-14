---
name: check-geoai-lab
description: "Use this skill before committing changes to a lab notebook in the University-GeoAI repo, or when asked to audit/lint/validate a notebook, check for leaked secrets, or verify naming/Colab-badge conventions. Runs a script that checks a notebook's filename against the Lab_<n><letter>_<Description>.ipynb / Mod<module>_Lab<n><letter>_<Description>.ipynb convention, verifies the first cell is a Colab badge whose link matches the actual filename, and scans all cell source and outputs for embedded credentials (AWS keys, GitHub/API tokens, GCP service-account JSON, private key blocks). Use --all to sweep every lab in the repo. Not for editing content — pair with new-geoai-lab when scaffolding, or fix findings manually."
---

# Check a GeoAI lab notebook against repo conventions

This repo has no CI or automated tests (see `CLAUDE.md`) — this script is the
closest thing to a lint check, and should be run on any notebook you create or
edit before it's committed.

## Steps

1. Run the checker on the notebook(s) you touched:

   ```bash
   python3 .claude/skills/check-geoai-lab/check_lab.py Lab_10_My_New_Lab.ipynb
   ```

   Or sweep the whole repo:

   ```bash
   python3 .claude/skills/check-geoai-lab/check_lab.py --all
   ```

2. Read the findings:
   - `error` — must fix before committing: filename doesn't match the naming
     convention, missing/malformed Colab badge, badge URL pointing at a
     different filename than the notebook's actual name, or a pattern that
     looks like a leaked credential (AWS key, GitHub/API token, GCP
     service-account JSON, PEM private key block) in a cell's source or
     output. The script exits non-zero if any `error` finding exists.
   - `warn` — worth a look but not blocking: e.g. no Aim/Overview/Introduction
     heading found. Several existing labs in this repo intentionally open
     straight into "Imports and Setup" instead, so treat this as a nudge, not
     a hard rule.

3. If a badge-URL mismatch is found, the fix is almost always to update the
   filename inside the badge's `<a href>` in the notebook's first cell to
   match the real filename — don't rename the file to match a stale badge.

4. A credential-pattern hit is a strong signal to open the flagged cell and
   confirm: if it's real, remove it and rotate the credential outside this
   session; if it's a placeholder (e.g. `sk-...` used as example text), it's
   still worth rewording so it can't be mistaken for a real secret later.

5. This script only flags things heuristically — it won't catch every
   secret shape or every convention violation, and a clean run doesn't
   guarantee the notebook is otherwise correct. Use it as a fast first pass,
   not a substitute for actually reading the diff.
