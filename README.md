# MMLEAv2 Regional Summer Temperature Uncertainty Project

Repository initialization for the seminar topic:

**Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2**

## Current status

- Project structure initialized.
- Raw MMLEAv2 NetCDF files are present under `data/raw/`, list in `data_manifest.csv`
- Core pipeline scripts are implemented (manifest, indicators, uncertainty, bootstrap, figures, report).
- Generated outputs are available under `data/interim/`, `data/processed/`, `tables/`, `figures/`, and `report/`.

## Important guardrails

- Main dataset: MMLEAv2
- Main variable: `tas`
- Main scenario: SSP370
- Main models: ACCESS-ESM1-5, CanESM5, CESM2, E3SMv2, MPI-GE CMIP6
- Main analysis: all available members by model (equal model-level weighting)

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
    ... (MMLEAv2 NetCDF files)
  interim/
    bootstrap_replicates.csv
    model_period_stats.csv
    model_snr_internal.csv
    regional_jja_annual.csv
    regional_period_tas.csv
    region_grid_cells.csv
  processed/
    indicators.csv
    model_forced_response.csv
    multimodel_forced_response.csv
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
  bootstrap_ci_c_model.png
  snr_internal_total.png
  uncertainty_contributions.png
  uncertainty_variance_components.png
tables/
  balanced20_sensitivity.csv
  bootstrap_ci.csv
  bootstrap_validation.csv
  figure_index.csv
  indicator_validation.csv
  report_render_log.csv
  snr_metrics.csv
  uncertainty_components.csv
  uncertainty_validation.csv
report/
  report.qmd
  report.pdf
  report.docx
environment.yml
README.md
```
