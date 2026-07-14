---
name: new-geoai-lab
description: "Use this skill when adding a new lab notebook to the University-GeoAI course repo — e.g. 'add a new lab', 'create Lab 10', 'scaffold a notebook for the flood mapping module'. Generates a valid .ipynb with the repo's required first-cell Colab badge, standard section structure (Aim/Learning objectives/Install/Import/Key takeaways/References), and comment-banner code cell style, and checks the filename against the Lab_<n><letter>_<Description>.ipynb / Mod<module>_Lab<n><letter>_<Description>.ipynb naming convention. Do not use for editing existing labs — only for creating new ones."
---

# Scaffold a new GeoAI lab notebook

This repo (see root `CLAUDE.md`) is a collection of standalone Jupyter notebooks
for a GeoAI course, each meant to open and run independently in Google Colab.
Every lab follows the same skeleton, so generate it with the script rather than
hand-writing notebook JSON.

## Steps

1. Pick a filename that fits the existing numbering. List current labs
   (`ls Lab_*.ipynb Mod*_Lab*.ipynb`) to find the next free number/letter in the
   right module — see the "Lab naming and progression" table in `CLAUDE.md` for
   what each existing number range covers, so the new lab slots into a sensible
   place conceptually (don't just pick the highest unused number without
   checking it fits the topic progression).

2. Run the scaffold script from this skill directory:

   ```bash
   python3 .claude/skills/new-geoai-lab/scaffold_lab.py \
       Lab_10_Time_Series_Analysis_for_Land_Cover_Change.ipynb \
       "Time Series Analysis for Land Cover Change" \
       --aim "This lab introduces time series methods for detecting land cover change."
   ```

   This creates the notebook in the repo root with:
   - A first markdown cell containing the "Open in Colab" badge, pre-filled
     with the correct filename in the URL.
   - Title (H1) + Aim + Learning objectives skeleton.
   - "Install required libraries" / "Import required libraries" sections using
     the repo's comment-banner code style (`# --- Import required libraries ---`).
   - A placeholder Earth Engine auth cell (`ee.Authenticate()` /
     `ee.Initialize(project='your-gee-project-id')`) — this is a placeholder,
     never fill in a real personal project id or credential in what gets committed.
   - Empty "Key takeaways" / "References" closing sections.

3. Fill in the lab-specific content: replace placeholder pip installs/imports,
   add the lab's actual sections between Import and Key takeaways, and write
   real Learning objectives bullets. Keep the heavy pedagogical markdown style
   (state the Aim/Overview before diving into code) — don't strip it down to
   bare code cells.

4. If this lab is the public/GitHub-safe counterpart of a private authoring
   notebook (see the `_GitHub`-suffix convention in `CLAUDE.md`), strip any
   secrets/large outputs and make sure the Colab badge points at the
   `_GitHub`-suffixed filename, not the private one.

5. By default the Colab badge points at `ck1972/University-GeoAI` (the upstream
   course repo), matching every existing notebook in this repo. Pass
   `--repo <owner>/University-GeoAI` to the script only if you deliberately
   want the new lab's badge to open from this fork instead of upstream.
