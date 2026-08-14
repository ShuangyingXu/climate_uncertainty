# Climate uncertainty seminar project

Workflow-aware modular MMLEAv2 regional JJA temperature uncertainty project.

## Quick start

### 1) Repository structure

- `data/`
	- `raw/mmleav2/`: source NetCDF files.
	- `interim/`: intermediate outputs from early steps.
	- `processed/`: cleaned indicator outputs (baseline, anomalies, period means).
- `src/climate_uncertainty/`: modular step implementations (`step01_...` to `step09_...`) plus shared `utils/` and `config/`.
- `scripts/`: thin run entry points for each step.
- `tables/`: final/diagnostic tabular outputs used for analysis and report.
- `figures/main/` and `figures/appendix/`: generated figure outputs.
- `report/` and `report/output/`: seminar report files and report-facing CSV tables.

### 2) How to run the code

Create and activate the environment:

```bash
conda env create -f environment.yml
conda activate climate_uncertainty
```

Run steps one-by-one from project root:

```bash
python scripts/run_00_workflow_check.py
python scripts/run_01_inventory.py
python scripts/run_02_preprocessing.py
python scripts/run_03_indicator.py
python scripts/run_04_forced_response.py
python scripts/run_05_uncertainty_decomposition.py
python scripts/run_06_projection_diagnostics.py
python scripts/run_07_robustness.py
python scripts/run_08_figures.py
python scripts/run_09_report.py
```

Notes:

- `scripts/run_all.py` is currently a placeholder and raises `NotImplementedError`.
- If your machine has multiple Python environments, use the environment interpreter explicitly when needed.

### 3) Where results are written

- Step 01 metadata: `metadata/raw_data_inventory.csv`, `metadata/data_manifest.csv`.
- Step 02-03 data products: `data/interim/` and `data/processed/`.
- Step 04-07 analysis tables: `tables/core_results/`, `tables/diagnostics/`, `tables/robustness/`.
- Step 08 figures: `figures/main/`, `figures/appendix/`.
- Step 09 report package:
	- `report/seminar_report.md`
	- `report/seminar_report.qmd`
	- `report/output/` (report-facing CSV tables)

### 4) Technical settings

- Python and packages are defined in `environment.yml` (Python 3.11, xarray, pandas, numpy, scipy, matplotlib, cartopy, pytest, etc.).
- Test import path is configured in `pyproject.toml` via `pythonpath = ['src']`.
- The expected scientific scope in this repository is MMLEAv2, `tas`, SSP370, and regions NEU/WCE/MED.
- Step 00 validates `workflow.md` content. If `workflow.md` is missing, Step 00 will fail by design.
