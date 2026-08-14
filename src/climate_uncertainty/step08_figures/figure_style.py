"""Shared style and ordering helpers for Step 08 figures."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg", force=True)

import matplotlib.pyplot as plt
import pandas as pd

REGION_ORDER: tuple[str, ...] = ("NEU", "WCE", "MED")
PERIOD_ORDER: tuple[str, ...] = ("P1", "P2", "P3")
PERIOD_LABELS: dict[str, str] = {
	"P1": "2021-2040",
	"P2": "2041-2060",
	"P3": "2081-2100",
}
MODEL_ORDER: tuple[str, ...] = (
	"ACCESS-ESM1-5",
	"CanESM5",
	"CESM2(CMIP6)",
	"E3SMv2",
	"MPI-ESM1-2-LR",
)

REGION_COLORS: dict[str, str] = {
	"NEU": "#1f77b4",
	"WCE": "#ff7f0e",
	"MED": "#2ca02c",
}

PERIOD_COLORS: dict[str, str] = {
	"P1": "#E7D1D7",
	"P2": "#C49CAA",
	"P3": "#8C6B76",
}

TEXT_SCALE: float = 1.5


def scaled_fontsize(size: float) -> float:
	"""Return a figure font size scaled for publication readability."""
	return float(size) * TEXT_SCALE


def apply_figure_style() -> None:
	"""Apply consistent figure style for all Step 08 outputs."""
	plt.style.use("seaborn-v0_8-whitegrid")
	plt.rcParams.update(
		{
			"figure.dpi": 140,
			"savefig.dpi": 220,
			"font.size": scaled_fontsize(10),
			"axes.titlesize": scaled_fontsize(12),
			"axes.labelsize": scaled_fontsize(10),
			"figure.titlesize": scaled_fontsize(12),
			"legend.fontsize": scaled_fontsize(9),
			"legend.title_fontsize": scaled_fontsize(10),
			"xtick.labelsize": scaled_fontsize(9),
			"ytick.labelsize": scaled_fontsize(9),
		}
	)


def ensure_output_parent(path: Path) -> None:
	"""Create parent directory for a figure output path."""
	path.parent.mkdir(parents=True, exist_ok=True)


def sort_region_period(frame: pd.DataFrame) -> pd.DataFrame:
	"""Return a copy sorted by configured region and period order."""
	sorted_frame = frame.copy()
	if "region" in sorted_frame.columns:
		sorted_frame["region"] = pd.Categorical(
			sorted_frame["region"], categories=list(REGION_ORDER), ordered=True
		)
	if "period_id" in sorted_frame.columns:
		sorted_frame["period_id"] = pd.Categorical(
			sorted_frame["period_id"], categories=list(PERIOD_ORDER), ordered=True
		)
	return sorted_frame.sort_values(
		[column for column in ("region", "period_id") if column in sorted_frame.columns]
	).reset_index(drop=True)


def region_period_label(frame: pd.DataFrame) -> pd.Series:
	"""Build compact labels for region-period points."""
	return frame["region"].astype(str) + "-" + frame["period_id"].astype(str)

