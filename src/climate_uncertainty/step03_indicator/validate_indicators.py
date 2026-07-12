"""Validate and orchestrate Step 03 indicator outputs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import yaml

from climate_uncertainty.step03_indicator.compute_anomalies import (
	compute_annual_anomalies,
	write_anomalies_table,
)
from climate_uncertainty.step03_indicator.compute_baseline import (
	compute_baseline_table,
	write_baseline_table,
)
from climate_uncertainty.step03_indicator.compute_period_means import (
	FuturePeriod,
	compute_period_mean_warming,
	write_period_means_table,
)

ANNUAL_REQUIRED_COLUMNS: tuple[str, ...] = ("model", "member", "year", "region", "jja_mean_temperature")
KEY_COLUMNS: tuple[str, ...] = ("model", "member", "region")


@dataclass(frozen=True)
class BaselinePeriod:
	"""Baseline period metadata from metadata/periods.yml."""

	period_id: str
	label: str
	start_year: int
	end_year: int


@dataclass(frozen=True)
class IndicatorPeriods:
	"""Full period configuration for Step 03 indicator calculation."""

	baseline: BaselinePeriod
	future: tuple[FuturePeriod, ...]


@dataclass(frozen=True)
class Step03IndicatorResult:
	"""Result summary for Step 03 run."""

	baseline_path: Path
	anomalies_path: Path
	period_means_path: Path
	baseline_rows: int
	anomalies_rows: int
	period_means_rows: int


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def load_indicator_periods(periods_yaml_path: Path) -> IndicatorPeriods:
	"""Load baseline and future periods from metadata/periods.yml."""
	with periods_yaml_path.open("r", encoding="utf-8") as handle:
		raw = yaml.safe_load(handle)

	if not isinstance(raw, dict):
		raise ValueError("Period metadata must be a mapping.")

	baseline_raw = raw.get("baseline")
	if not isinstance(baseline_raw, dict) or "P0" not in baseline_raw:
		raise ValueError("Period metadata must contain baseline.P0.")

	p0 = baseline_raw["P0"]
	baseline = BaselinePeriod(
		period_id="P0",
		label=str(p0["label"]),
		start_year=int(p0["start"]),
		end_year=int(p0["end"]),
	)

	future_raw = raw.get("future")
	if not isinstance(future_raw, dict):
		raise ValueError("Period metadata must contain a 'future' mapping.")

	future_periods: list[FuturePeriod] = []
	for period_id in ("P1", "P2", "P3"):
		if period_id not in future_raw:
			raise ValueError(f"Missing required future period '{period_id}' in metadata/periods.yml.")
		period_raw = future_raw[period_id]
		future_periods.append(
			FuturePeriod(
				period_id=period_id,
				label=str(period_raw["label"]),
				start_year=int(period_raw["start"]),
				end_year=int(period_raw["end"]),
			)
		)

	return IndicatorPeriods(baseline=baseline, future=tuple(future_periods))


def read_annual_temperature_input(annual_input_path: Path) -> pd.DataFrame:
	"""Read and validate annual regional JJA temperature input."""
	annual = pd.read_csv(annual_input_path)
	_require_columns(annual, ANNUAL_REQUIRED_COLUMNS)
	if annual.empty:
		raise ValueError("Annual regional JJA temperature input is empty.")

	frame = annual.copy()
	try:
		frame["year"] = frame["year"].astype(int)
	except (TypeError, ValueError) as exc:
		raise ValueError("Column 'year' must be integer-like.") from exc

	if frame.duplicated(subset=[*KEY_COLUMNS, "year"]).any():
		raise ValueError("Input annual data contains duplicate model/member/region/year rows.")

	return frame


def _validate_no_member_pooling(
	annual_temperature: pd.DataFrame,
	period_means: pd.DataFrame,
	future_periods: tuple[FuturePeriod, ...],
) -> None:
	expected_by_model = annual_temperature.groupby("model")["member"].nunique()
	for model_name, expected_count in expected_by_model.items():
		model_period_means = period_means.loc[period_means["model"] == model_name]
		for period in future_periods:
			observed_count = model_period_means.loc[
				model_period_means["period_id"] == period.period_id, "member"
			].nunique()
			if observed_count != int(expected_count):
				raise ValueError(
					"Member pooling or member loss detected in period means: "
					f"model={model_name}, period={period.period_id}, "
					f"expected_members={int(expected_count)}, observed_members={observed_count}."
				)


def validate_indicator_outputs(
	annual_temperature: pd.DataFrame,
	baseline: pd.DataFrame,
	anomalies: pd.DataFrame,
	period_means: pd.DataFrame,
	periods: IndicatorPeriods,
) -> None:
	"""Validate Step 03 outputs for completeness and no-member-pooling constraints."""
	unique_keys = annual_temperature.loc[:, KEY_COLUMNS].drop_duplicates()

	if len(baseline) != len(unique_keys):
		raise ValueError(
			"Baseline output row count mismatch. "
			f"Expected {len(unique_keys)}, found {len(baseline)}."
		)

	if len(anomalies) != len(annual_temperature):
		raise ValueError(
			"Anomaly output row count mismatch. "
			f"Expected {len(annual_temperature)}, found {len(anomalies)}."
		)

	expected_period_rows = len(unique_keys) * len(periods.future)
	if len(period_means) != expected_period_rows:
		raise ValueError(
			"Period-mean output row count mismatch. "
			f"Expected {expected_period_rows}, found {len(period_means)}."
		)

	_validate_no_member_pooling(annual_temperature, period_means, periods.future)


def run_step03_indicator(
	project_root: Path,
	annual_input_path: Path | None = None,
	periods_yaml_path: Path | None = None,
	baseline_output_path: Path | None = None,
	anomalies_output_path: Path | None = None,
	period_means_output_path: Path | None = None,
) -> Step03IndicatorResult:
	"""Run Step 03: baseline, anomalies, and period-mean warming outputs."""
	root = project_root.resolve()

	annual_csv = annual_input_path.resolve() if annual_input_path else root / "data" / "interim" / "annual_regional_jja_temperature.csv"
	periods_yaml = periods_yaml_path.resolve() if periods_yaml_path else root / "metadata" / "periods.yml"
	baseline_csv = (
		baseline_output_path.resolve()
		if baseline_output_path
		else root / "data" / "processed" / "baseline_regional_jja_temperature_1995_2014.csv"
	)
	anomalies_csv = (
		anomalies_output_path.resolve()
		if anomalies_output_path
		else root / "data" / "processed" / "annual_regional_jja_anomalies.csv"
	)
	period_means_csv = (
		period_means_output_path.resolve()
		if period_means_output_path
		else root / "data" / "processed" / "period_mean_regional_jja_warming.csv"
	)

	periods = load_indicator_periods(periods_yaml)
	annual_temperature = read_annual_temperature_input(annual_csv)

	baseline = compute_baseline_table(
		annual_temperature=annual_temperature,
		baseline_start_year=periods.baseline.start_year,
		baseline_end_year=periods.baseline.end_year,
		baseline_label=periods.baseline.label,
	)
	write_baseline_table(baseline, baseline_csv)

	anomalies = compute_annual_anomalies(annual_temperature=annual_temperature, baseline=baseline)
	write_anomalies_table(anomalies, anomalies_csv)

	period_means = compute_period_mean_warming(anomalies=anomalies, future_periods=periods.future)
	write_period_means_table(period_means, period_means_csv)

	validate_indicator_outputs(
		annual_temperature=annual_temperature,
		baseline=baseline,
		anomalies=anomalies,
		period_means=period_means,
		periods=periods,
	)

	return Step03IndicatorResult(
		baseline_path=baseline_csv,
		anomalies_path=anomalies_csv,
		period_means_path=period_means_csv,
		baseline_rows=len(baseline),
		anomalies_rows=len(anomalies),
		period_means_rows=len(period_means),
	)
