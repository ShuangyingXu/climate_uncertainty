"""Compute total and internal-only signal-to-noise ratios for Step 06."""

from __future__ import annotations

import pandas as pd

REQUIRED_UNCERTAINTY_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"multimodel_mean_warming",
	"internal_sd",
	"total_sd",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_signal_to_noise_ratios(uncertainty_decomposition: pd.DataFrame) -> pd.DataFrame:
	"""Compute SNR_total and SNR_internal from multi-model mean and SD terms."""
	_require_columns(uncertainty_decomposition, REQUIRED_UNCERTAINTY_COLUMNS)
	frame = uncertainty_decomposition.copy()
	if frame.empty:
		raise ValueError("Input uncertainty_decomposition.csv is empty.")

	if frame.duplicated(subset=["region", "period_id"]).any():
		raise ValueError("Duplicate rows found for region/period_id in uncertainty_decomposition.csv.")

	if (frame["internal_sd"] <= 0.0).any():
		bad = frame.loc[frame["internal_sd"] <= 0.0, ["region", "period_id"]].head(5).to_dict("records")
		raise ValueError(f"internal_sd must be > 0 for SNR calculation. Examples: {bad}")
	if (frame["total_sd"] <= 0.0).any():
		bad = frame.loc[frame["total_sd"] <= 0.0, ["region", "period_id"]].head(5).to_dict("records")
		raise ValueError(f"total_sd must be > 0 for SNR calculation. Examples: {bad}")

	frame["absolute_signal"] = frame["multimodel_mean_warming"].abs()
	frame["internal_snr"] = frame["absolute_signal"] / frame["internal_sd"]
	frame["total_snr"] = frame["absolute_signal"] / frame["total_sd"]

	return frame.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"multimodel_mean_warming",
			"internal_sd",
			"total_sd",
			"internal_snr",
			"total_snr",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
