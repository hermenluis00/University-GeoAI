# CLAUDE.md

Guidance for Claude Code (and other AI assistants) working in this repository.

## What this project is

This is a **university course's teaching material** for GeoAI (Geospatial
Artificial Intelligence) — a progression of hands-on labs that take students
from basic Python/geospatial ML through deep learning for remote sensing.
There is no application, library, or service here: the repository *is* the
curriculum. Every deliverable is a self-contained **Jupyter notebook** designed
to be opened and run in **Google Colab** (each notebook opens with an
"Open in Colab" badge cell).

Do not look for a package structure, `src/` layout, tests, or CI — none exist,
and none should be introduced unless the user explicitly asks for a
restructuring. Treat each `.ipynb` as an independent tutorial document.

## Repository layout

| Path | Purpose |
|---|---|
| `Lab_*.ipynb`, `Mod2_Lab*.ipynb` | The course labs, in rough teaching order (see below). |
| `Building Footprint Extraction with U-Net.html` | A standalone interactive HTML walkthrough (styled step-by-step tutorial page, not notebook-derived) mirroring the U-Net building-segmentation lab content. |
| `README.md` | One-line repo description. |

### Lab naming and progression

Notebooks follow a `Lab_<number><optional letter>_<Description>.ipynb` or
`Mod<module>_Lab<number><letter>_<Description>.ipynb` pattern, roughly:

- **Lab 1a–1c**: intro to GeoAI/Python, geospatial ML fundamentals, preparing
  GEE land-cover training datasets (site-specific variants exist, e.g.
  Bulawayo vs. Colombo District — these are parallel case studies, not
  duplicates to merge).
- **Lab 2 / 2b / 2C**: comparing ML models, AGBD (above-ground biomass density)
  regression with GEDI + Sentinel-2, Sentinel-2 + Random Forest land-cover
  mapping.
- **Lab 3–4**: flood mapping with U-Net + Grad-CAM explainability (XAI);
  TorchGeo-based satellite image classification with data augmentation + XAI.
- **Lab 6a–6d**: building/refining AGBD training data and regression modeling,
  including a `_GitHub` variant of 6d — a GitHub-safe copy of the Colab
  notebook (secrets/large-output stripped). When both variants of a lab exist,
  treat the `_GitHub`-suffixed one as the public-facing copy and keep them in
  sync if editing shared content.
- **Lab 7a–9**: land-cover classification (RF), explainable ML in geospatial
  analysis, spatial transferability scaling, unsupervised ML.
- **Module 2 / `Mod2_Lab3*`**: a second module on building-footprint
  segmentation (U-Net, pretrained U-Net, TorchGeo + DeepLabV3+, Grad-CAM XAI).

## Working with these notebooks

- **Colab is the primary runtime.** Every notebook starts with a markdown cell
  containing a Colab badge (`colab.research.google.com/github/.../blob/main/...`).
  Preserve this first cell, and keep its link path consistent with the
  notebook's actual filename/location if you rename or move a file. Badges
  currently point at `ck1972/University-GeoAI` (the upstream course repo this
  content derives from) — be aware of that when reconciling forked vs.
  upstream content.
- **No dependency manifest.** There's no `requirements.txt`/`environment.yml`;
  each notebook installs what it needs inline via `!pip install ...` cells,
  Colab-style. Follow this convention for new notebooks rather than
  introducing a central dependency file.
- **Google Earth Engine usage.** Many notebooks call `ee.Authenticate()` then
  `ee.Initialize(project='<some-project-id>')`. Project IDs seen in these
  notebooks (e.g. `ee-kamusoko-test`) are instructor/personal GEE Cloud
  project IDs — if adapting a notebook, treat any hardcoded project ID as a
  placeholder to swap, not a shared credential, and never commit real
  credentials, tokens, or service-account keys into a notebook's cell output.
- **Heavy geospatial/ML stack.** Expect `ee`, `geopandas`, `rasterio`,
  `scikit-learn`, `torch`, `torchgeo`, `matplotlib` across notebooks — deep
  learning labs (U-Net, DeepLabV3+, TorchGeo) are GPU-oriented and assume a
  Colab GPU runtime.
- **Notebook style to match:**
  - Heavy pedagogical markdown: each lab states an "Aim"/"Overview" and often
    "Learning objectives" before diving into code — preserve this narrative
    structure when editing, don't reduce it to bare code.
  - Code cells frequently use a comment-banner style to label sections, e.g.:
    ```python
    # --------------------------
    # Import required libraries
    # --------------------------
    ```
    Match this style in new or edited cells for consistency.
  - Clear cell outputs are not stripped before commit (outputs are committed
    as-is from Colab) — don't feel obligated to strip them unless asked, but
    never commit outputs containing credentials, tokens, or personal file
    paths.
- **Don't extract shared code into a shared module.** Notebooks are
  intentionally self-contained/standalone so a student can open any single
  one in Colab and run it without cloning the repo or installing a local
  package. Avoid introducing cross-notebook imports or a `utils.py` unless the
  user explicitly asks for that restructuring.

## Conventions to follow

- **Commit style:** nearly all history is auto-generated (`"Created using
  Colab"`, `"Add files via upload"`) from editing/saving directly in Colab's
  GitHub integration, not from local git workflows. When making manual commits
  here, plain descriptive messages are fine — there's no enforced convention,
  but note that this diverges from the auto-generated style, which is normal.
- **No tests, linting, or CI exist for this repo** — correctness is judged by
  whether the notebook runs top-to-bottom in Colab and teaches the intended
  concept clearly, not by automated checks.
- When adding a new lab, follow the existing naming scheme (`Lab_<n><letter>_
  <Description>.ipynb` or `Mod<module>_Lab<n><letter>_<Description>.ipynb`) so
  it sorts sensibly alongside existing labs and slots into the right module.
