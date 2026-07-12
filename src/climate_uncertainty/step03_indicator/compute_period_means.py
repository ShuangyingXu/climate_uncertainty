"""Compute period-mean regional JJA warming indicators for Step 03."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

KEY_COLUMNS: tuple[str, ...] = ("model", "member", "region")
REQUIRED_ANOMALY_COLUMNS: tuple[str, ...] = (
	"model",
	"member",
	"year",
	"region",
	"baseline_period",
	"jja_temperature_anomaly",
)


@dataclass(frozen=True)
class FuturePeriod:
	"""Future period metadata from metadata/periods.yml."""

	period_id: str
	label: str
	start_year: int
	end_year: int

	@property
	def years(self) -> set[int]:
		return set(range(self.start_year, self.end_year + 1))


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _validate_future_period_coverage(anomalies: pd.DataFrame, future_periods: tuple[FuturePeriod, ...]) -> None:
	coverage_errors: list[str] = []
	for key_values, group in anomalies.groupby(list(KEY_COLUMNS), sort=False):
		group_years = set(group["year"].astype(int).tolist())
		for period in future_periods:
			missing_years = sorted(period.years - group_years)
			if missing_years:
				coverage_errors.append(
					f"{key_values}, {period.period_id}: missing years {missing_years[:5]}"
				)

	if coverage_errors:
		raise ValueError(
			"Period means require full annual anomaly coverage for every future period and every "
			"model/member/region combination. "
			f"Examples: {coverage_errors[:5]}"
		)


def compute_period_mean_warming(
	anomalies: pd.DataFrame,
	future_periods: tuple[FuturePeriod, ...],
) -> pd.DataFrame:
	"""Compute Y_{m,r,R,P} for P in {P1, P2, P3} without pooling members."""
	_require_columns(anomalies, REQUIRED_ANOMALY_COLUMNS)
	if not future_periods:
		raise ValueError("At least one future period is required to compute period means.")

	frame = anomalies.copy()
	try:
		frame["year"] = frame["year"].astype(int)
	except (TypeError, ValueError) as exc:
		raise ValueError("Column 'year' must be integer-like.") from exc

	if frame.duplicated(subset=[*KEY_COLUMNS, "year"]).any():
		raise ValueError("Duplicate anomaly rows found for model/member/region/year.")

	_validate_future_period_coverage(frame, future_periods)

	period_rows: list[pd.DataFrame] = []
	for period in future_periods:
		period_slice = frame.loc[
			(frame["year"] >= period.start_year) & (frame["year"] <= period.end_year),
			[*KEY_COLUMNS, "baseline_period", "jja_temperature_anomaly"],
		]
		if period_slice.empty:
			raise ValueError(f"No anomaly rows found for period {period.period_id} ({period.label}).")

		period_mean = (
			period_slice.groupby(list(KEY_COLUMNS), as_index=False)
			.agg(
				baseline_period=("baseline_period", "first"),
				period_mean_jja_warming=("jja_temperature_anomaly", "mean"),
			)
			.assign(period_id=period.period_id, period=period.label)
		)
		period_rows.append(period_mean)

	combined = pd.concat(period_rows, ignore_index=True)
	return combined.loc[
		:,
		[
			"model",
			"member",
			"region",
			"period_id",
			"period",
			"baseline_period",
			"period_mean_jja_warming",
		],
	].sort_values(["model", "member", "region", "period_id"]).reset_index(drop=True)


def write_period_means_table(period_means: pd.DataFrame, output_path: Path) -> None:
	"""Write period-mean warming table to CSV."""
	output_path.parent.mkdir(parents=True, exist_ok=True)
	period_means.to_csv(output_path, index=False)
