# MMLEAv2 Regional Summer Temperature Uncertainty Project

Repository initialization for the seminar topic:

**Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2**

## Current status

- Project structure initialized.
- No raw climate data downloaded yet.
- Scripts and notebooks are scaffolded with placeholders.

## Important guardrails

- Main dataset: MMLEAv2
- Main variable: `tas`
- Main scenario: SSP370
- Main models: ACCESS-ESM1-5, CanESM5, CESM2, E3SMv2, MPI-GE CMIP6
- Main analysis: all available members by model (equal model-level weighting)
- Balanced 20-member design: sensitivity only
- Scenario uncertainty: optional, secondary

## Setup

Create and activate environment:

```bash
conda env create -f environment.yml
conda activate mmleav2-uncertainty
```

## Pipeline

```bash
python scripts/01_make_manifest.py
python scripts/02_compute_indicators.py
python scripts/03_compute_uncertainty.py
python scripts/04_bootstrap.py
python scripts/05_plot_figures.py
python scripts/06_render_report.py
```

## Data access note

Raw MMLEAv2 files should be placed under `data/raw/`.

TODO(GDEX): configure local access/sync from GDEX before running full processing.

## Directory overview

```text
data/
  raw/
  interim/
  processed/
metadata/
  selected_models.csv
  regions.yml
  data_manifest.csv
notebooks/
  01_explore_files.ipynb
  02_check_indicators.ipynb
scripts/
  01_make_manifest.py
  02_compute_indicators.py
  03_compute_uncertainty.py
  04_bootstrap.py
  05_plot_figures.py
  06_render_report.py
figures/
tables/
report/
  report.qmd
  report.pdf
  report.docx
environment.yml
README.md
```
