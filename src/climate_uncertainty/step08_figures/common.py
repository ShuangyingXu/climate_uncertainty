"""Shared data loading and validation for Step 08 figure generation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from matplotlib.figure import Figure
import pandas as pd
import yaml

from climate_uncertainty.step08_figures.figure_style import (
    MODEL_ORDER,
    PERIOD_LABELS,
    PERIOD_ORDER,
    REGION_ORDER,
    scaled_fontsize,
)


@dataclass(frozen=True)
class Step08Inputs:
    """All tables required to build Step 08 figures."""

    internal_variability: pd.DataFrame
    model_uncertainty: pd.DataFrame
    uncertainty_decomposition: pd.DataFrame
    contribution_percent: pd.DataFrame
    model_forced_response: pd.DataFrame
    period_mean_regional_warming: pd.DataFrame
    annual_regional_anomalies: pd.DataFrame
    prediction_ranges: pd.DataFrame
    signal_to_noise_ratios: pd.DataFrame
    threshold_exceedance_probabilities: pd.DataFrame
    regional_temporal_summary: pd.DataFrame
    bootstrap_confidence_intervals: pd.DataFrame
    balanced_20_member_sensitivity: pd.DataFrame
    region_names: dict[str, str]


REQUIRED_REGION_PERIOD_COLUMNS: tuple[str, ...] = (
    "region",
    "period_id",
    "period",
    "baseline_period",
)

EXPECTED_REGION_PERIOD_ROWS = len(REGION_ORDER) * len(PERIOD_ORDER)
EXPECTED_BASELINE_PERIOD = "1995-2014"
EXPECTED_THRESHOLDS: tuple[float, ...] = (2.0, 3.0)
EXPECTED_YEAR_MIN = 1995
EXPECTED_YEAR_MAX = 2100


def save_figure_without_titles(
    fig: Figure,
    output_path: Path,
    **savefig_kwargs: object,
) -> None:
    """Save a figure after removing figure-level titles while keeping subplot titles."""
    for axis in fig.axes:
        title_text = axis.get_title().strip()
        if title_text.startswith("Figure"):
            axis.set_title("")
        elif title_text:
            axis.set_title(title_text, fontsize=scaled_fontsize(9), pad=12)

    suptitle = getattr(fig, "_suptitle", None)
    if suptitle is not None:
        suptitle.set_text("")

    fig.savefig(output_path, **savefig_kwargs)


def _read_csv(path: Path, table_name: str, required_columns: tuple[str, ...]) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Missing required input for Step 08: {table_name}: {path}")
    data = pd.read_csv(path)
    missing_columns = [column for column in required_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(
            f"{table_name} is missing required column(s) for Step 08: {missing_columns}"
        )
    if data.empty:
        raise ValueError(f"{table_name} is empty, cannot generate Step 08 figures.")
    return data


def _validate_region_period_grid(data: pd.DataFrame, table_name: str) -> None:
    key_cols = ["region", "period_id", "period", "baseline_period"]
    unique_rows = data.loc[:, key_cols].drop_duplicates()
    if len(unique_rows) != EXPECTED_REGION_PERIOD_ROWS:
        raise ValueError(
            f"{table_name} must contain {EXPECTED_REGION_PERIOD_ROWS} unique region-period rows. "
            f"Observed={len(unique_rows)}"
        )

    observed_regions = set(unique_rows["region"].astype(str).tolist())
    expected_regions = set(REGION_ORDER)
    if observed_regions != expected_regions:
        raise ValueError(
            f"{table_name} region coverage mismatch. "
            f"Missing={sorted(expected_regions - observed_regions)}, "
            f"Extra={sorted(observed_regions - expected_regions)}"
        )

    observed_periods = set(unique_rows["period_id"].astype(str).tolist())
    expected_periods = set(PERIOD_ORDER)
    if observed_periods != expected_periods:
        raise ValueError(
            f"{table_name} period coverage mismatch. "
            f"Missing={sorted(expected_periods - observed_periods)}, "
            f"Extra={sorted(observed_periods - expected_periods)}"
        )

    observed_period_labels = {
        (str(period_id), str(period))
        for period_id, period in unique_rows[["period_id", "period"]].drop_duplicates().itertuples(index=False)
    }
    expected_period_labels = {
        (period_id, PERIOD_LABELS[period_id]) for period_id in PERIOD_ORDER
    }
    if observed_period_labels != expected_period_labels:
        raise ValueError(
            f"{table_name} period label mismatch. "
            f"Missing={sorted(expected_period_labels - observed_period_labels)}, "
            f"Extra={sorted(observed_period_labels - expected_period_labels)}"
        )

    baseline_values = set(unique_rows["baseline_period"].astype(str).tolist())
    if baseline_values != {EXPECTED_BASELINE_PERIOD}:
        raise ValueError(
            f"{table_name} baseline_period mismatch. "
            f"Expected={[EXPECTED_BASELINE_PERIOD]}, Observed={sorted(baseline_values)}"
        )


def _validate_models(model_forced_response: pd.DataFrame) -> None:
    if model_forced_response.duplicated(subset=["model", "region", "period_id"]).any():
        raise ValueError(
            "model_forced_response contains duplicate model/region/period_id rows."
        )

    observed_models = set(model_forced_response["model"].astype(str).unique().tolist())
    expected_models = set(MODEL_ORDER)
    if observed_models != expected_models:
        raise ValueError(
            "model_forced_response model coverage mismatch. "
            f"Missing={sorted(expected_models - observed_models)}, "
            f"Extra={sorted(observed_models - expected_models)}"
        )

    expected_model_count = len(MODEL_ORDER)
    coverage = (
        model_forced_response.groupby(["region", "period_id"], as_index=False)["model"]
        .nunique()
        .rename(columns={"model": "model_count"})
    )
    if (coverage["model_count"] != expected_model_count).any():
        bad = coverage.loc[coverage["model_count"] != expected_model_count].head(10).to_dict("records")
        raise ValueError(
            "model_forced_response must include all five models for each region/period. "
            f"Examples: {bad}"
        )

    member_count = pd.to_numeric(model_forced_response["member_count"], errors="coerce")
    invalid_member_count = member_count.isna() | (member_count <= 0)
    if invalid_member_count.any():
        bad = model_forced_response.loc[
            invalid_member_count,
            ["model", "region", "period_id", "member_count"],
        ].head(10).to_dict("records")
        raise ValueError(
            "model_forced_response has missing/invalid member_count values; "
            "this indicates missing members for one or more model-region-period groups. "
            f"Examples: {bad}"
        )

    non_integer_member_count = (~invalid_member_count) & ((member_count % 1) != 0)
    if non_integer_member_count.any():
        bad = model_forced_response.loc[
            non_integer_member_count,
            ["model", "region", "period_id", "member_count"],
        ].head(10).to_dict("records")
        raise ValueError(
            "model_forced_response member_count must be integer-valued. "
            f"Examples: {bad}"
        )


def _load_region_names(path: Path) -> dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"Missing required region metadata for Step 08: {path}")
    with path.open("r", encoding="utf-8") as handle:
        payload = yaml.safe_load(handle)

    if not isinstance(payload, dict) or "regions" not in payload:
        raise ValueError("metadata/regions.yml must contain a top-level 'regions' mapping.")

    regions = payload["regions"]
    if not isinstance(regions, dict):
        raise ValueError("metadata/regions.yml field 'regions' must be a mapping.")

    missing = [code for code in REGION_ORDER if code not in regions]
    if missing:
        raise ValueError(f"metadata/regions.yml missing required region code(s): {missing}")

    names: dict[str, str] = {}
    for code in REGION_ORDER:
        entry = regions.get(code, {})
        if not isinstance(entry, dict):
            raise ValueError(f"metadata/regions.yml entry for {code} must be a mapping.")
        name = str(entry.get("name", "")).strip()
        if not name:
            raise ValueError(f"metadata/regions.yml missing non-empty name for region {code}.")
        names[code] = name

    return names


def load_step08_inputs(project_root: Path) -> Step08Inputs:
    """Load and validate all Step 08 input files."""
    root = project_root.resolve()

    internal_variability = _read_csv(
        root / "tables" / "core_results" / "internal_variability.csv",
        "tables/core_results/internal_variability.csv",
        REQUIRED_REGION_PERIOD_COLUMNS + ("internal_variance", "internal_sd"),
    )
    model_uncertainty = _read_csv(
        root / "tables" / "core_results" / "model_uncertainty.csv",
        "tables/core_results/model_uncertainty.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + ("multimodel_mean_warming", "model_variance", "model_sd"),
    )
    uncertainty_decomposition = _read_csv(
        root / "tables" / "core_results" / "uncertainty_decomposition.csv",
        "tables/core_results/uncertainty_decomposition.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "multimodel_mean_warming",
            "internal_variance",
            "model_variance",
            "total_variance",
            "internal_sd",
            "model_sd",
            "total_sd",
        ),
    )
    contribution_percent = _read_csv(
        root / "tables" / "core_results" / "contribution_percent.csv",
        "tables/core_results/contribution_percent.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "internal_contribution",
            "model_contribution",
            "internal_contribution_percent",
            "model_contribution_percent",
        ),
    )
    model_forced_response = _read_csv(
        root / "tables" / "core_results" / "model_forced_response.csv",
        "tables/core_results/model_forced_response.csv",
        (
            "model",
            "region",
            "period_id",
            "period",
            "baseline_period",
            "member_count",
            "model_ensemble_mean_warming",
            "multimodel_mean_warming",
        ),
    )
    period_mean_regional_warming = _read_csv(
        root / "data" / "processed" / "period_mean_regional_jja_warming.csv",
        "data/processed/period_mean_regional_jja_warming.csv",
        (
            "model",
            "member",
            "region",
            "period_id",
            "period",
            "baseline_period",
            "period_mean_jja_warming",
        ),
    )
    annual_regional_anomalies = _read_csv(
        root / "data" / "processed" / "annual_regional_jja_anomalies.csv",
        "data/processed/annual_regional_jja_anomalies.csv",
        (
            "model",
            "member",
            "year",
            "region",
            "baseline_period",
            "jja_temperature_anomaly",
        ),
    )
    prediction_ranges = _read_csv(
        root / "tables" / "diagnostics" / "prediction_ranges.csv",
        "tables/diagnostics/prediction_ranges.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "multimodel_mean_warming",
            "quantile_05",
            "quantile_50",
            "quantile_95",
            "prediction_range_90_width",
        ),
    )
    signal_to_noise_ratios = _read_csv(
        root / "tables" / "diagnostics" / "signal_to_noise_ratios.csv",
        "tables/diagnostics/signal_to_noise_ratios.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "multimodel_mean_warming",
            "internal_sd",
            "total_sd",
            "internal_snr",
            "total_snr",
        ),
    )
    threshold_exceedance_probabilities = _read_csv(
        root / "tables" / "diagnostics" / "threshold_exceedance_probabilities.csv",
        "tables/diagnostics/threshold_exceedance_probabilities.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "threshold_c",
            "exceedance_probability",
            "multimodel_mean_warming",
            "total_sd",
            "total_snr",
        ),
    )
    regional_temporal_summary = _read_csv(
        root / "tables" / "diagnostics" / "regional_temporal_comparison_summary.csv",
        "tables/diagnostics/regional_temporal_comparison_summary.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "multimodel_mean_warming",
            "internal_sd",
            "model_sd",
            "total_sd",
            "internal_contribution",
            "model_contribution",
            "internal_snr",
            "total_snr",
            "probability_exceeding_2c",
            "probability_exceeding_3c",
        ),
    )
    bootstrap_confidence_intervals = _read_csv(
        root / "tables" / "robustness" / "bootstrap_confidence_intervals.csv",
        "tables/robustness/bootstrap_confidence_intervals.csv",
        REQUIRED_REGION_PERIOD_COLUMNS + ("metric", "estimate", "ci_lower", "ci_upper"),
    )
    balanced_20_member_sensitivity = _read_csv(
        root / "tables" / "robustness" / "balanced_20_member_sensitivity.csv",
        "tables/robustness/balanced_20_member_sensitivity.csv",
        REQUIRED_REGION_PERIOD_COLUMNS
        + (
            "full_internal_sd",
            "balanced_internal_sd",
            "full_total_sd",
            "balanced_total_sd",
            "full_internal_contribution",
            "balanced_internal_contribution",
            "full_total_snr",
            "balanced_total_snr",
            "full_internal_snr",
            "balanced_internal_snr",
        ),
    )

    for table_name, data in (
        ("internal_variability", internal_variability),
        ("model_uncertainty", model_uncertainty),
        ("uncertainty_decomposition", uncertainty_decomposition),
        ("contribution_percent", contribution_percent),
        ("model_forced_response", model_forced_response),
        ("prediction_ranges", prediction_ranges),
        ("signal_to_noise_ratios", signal_to_noise_ratios),
        ("threshold_exceedance_probabilities", threshold_exceedance_probabilities),
        ("regional_temporal_comparison_summary", regional_temporal_summary),
        ("bootstrap_confidence_intervals", bootstrap_confidence_intervals),
        ("balanced_20_member_sensitivity", balanced_20_member_sensitivity),
    ):
        _validate_region_period_grid(data, table_name)

    _validate_models(model_forced_response)

    # Validate coverage for member-level period warming used in Figure 08 full-range lines.
    warming_grid = period_mean_regional_warming.loc[
        :, ["region", "period_id", "period", "baseline_period"]
    ].drop_duplicates()
    _validate_region_period_grid(warming_grid, "period_mean_regional_jja_warming")

    warming_values = pd.to_numeric(
        period_mean_regional_warming["period_mean_jja_warming"], errors="coerce"
    )
    if warming_values.isna().any():
        raise ValueError(
            "data/processed/period_mean_regional_jja_warming.csv contains non-numeric "
            "period_mean_jja_warming values."
        )

    annual_regions = set(annual_regional_anomalies["region"].astype(str).unique().tolist())
    expected_regions = set(REGION_ORDER)
    if annual_regions != expected_regions:
        raise ValueError(
            "annual_regional_jja_anomalies region coverage mismatch. "
            f"Missing={sorted(expected_regions - annual_regions)}, "
            f"Extra={sorted(annual_regions - expected_regions)}"
        )

    annual_models = set(annual_regional_anomalies["model"].astype(str).unique().tolist())
    expected_models = set(MODEL_ORDER)
    if annual_models != expected_models:
        raise ValueError(
            "annual_regional_jja_anomalies model coverage mismatch. "
            f"Missing={sorted(expected_models - annual_models)}, "
            f"Extra={sorted(annual_models - expected_models)}"
        )

    annual_baseline = set(
        annual_regional_anomalies["baseline_period"].astype(str).unique().tolist()
    )
    if annual_baseline != {EXPECTED_BASELINE_PERIOD}:
        raise ValueError(
            "annual_regional_jja_anomalies baseline_period mismatch. "
            f"Expected={[EXPECTED_BASELINE_PERIOD]}, Observed={sorted(annual_baseline)}"
        )

    annual_years = pd.to_numeric(annual_regional_anomalies["year"], errors="coerce")
    if annual_years.isna().any():
        raise ValueError(
            "annual_regional_jja_anomalies contains non-numeric year values."
        )

    observed_year_min = int(annual_years.min())
    observed_year_max = int(annual_years.max())
    if observed_year_min != EXPECTED_YEAR_MIN or observed_year_max != EXPECTED_YEAR_MAX:
        raise ValueError(
            "annual_regional_jja_anomalies year-range mismatch. "
            f"Expected=[{EXPECTED_YEAR_MIN}, {EXPECTED_YEAR_MAX}], "
            f"Observed=[{observed_year_min}, {observed_year_max}]"
        )

    anomaly_values = pd.to_numeric(
        annual_regional_anomalies["jja_temperature_anomaly"], errors="coerce"
    )
    if anomaly_values.isna().any():
        raise ValueError(
            "annual_regional_jja_anomalies contains non-numeric "
            "jja_temperature_anomaly values."
        )

    if annual_regional_anomalies.duplicated(subset=["model", "member", "region", "year"]).any():
        raise ValueError(
            "annual_regional_jja_anomalies contains duplicate model/member/region/year rows."
        )

    expected_year_count = EXPECTED_YEAR_MAX - EXPECTED_YEAR_MIN + 1
    annual_coverage = (
        annual_regional_anomalies.groupby(["model", "member", "region"], as_index=False)["year"]
        .agg(min_year="min", max_year="max", n_years="nunique")
    )
    annual_bad = annual_coverage.loc[
        (annual_coverage["min_year"] != EXPECTED_YEAR_MIN)
        | (annual_coverage["max_year"] != EXPECTED_YEAR_MAX)
        | (annual_coverage["n_years"] != expected_year_count)
    ]
    if not annual_bad.empty:
        raise ValueError(
            "annual_regional_jja_anomalies has missing years for model/member/region rows. "
            f"Examples: {annual_bad.head(10).to_dict('records')}"
        )

    threshold_values = set(
        threshold_exceedance_probabilities["threshold_c"].astype(float).unique().tolist()
    )
    if threshold_values != set(EXPECTED_THRESHOLDS):
        raise ValueError(
            "threshold_exceedance_probabilities threshold coverage mismatch. "
            f"Expected={list(EXPECTED_THRESHOLDS)}, Observed={sorted(threshold_values)}"
        )

    threshold_grid = threshold_exceedance_probabilities.groupby(
        ["region", "period_id"], as_index=False
    )["threshold_c"].nunique()
    if not (threshold_grid["threshold_c"] == len(EXPECTED_THRESHOLDS)).all():
        raise ValueError(
            "Each region/period in threshold_exceedance_probabilities must include both "
            "2°C and 3°C probabilities."
        )

    region_names = _load_region_names(root / "metadata" / "regions.yml")

    return Step08Inputs(
        internal_variability=internal_variability,
        model_uncertainty=model_uncertainty,
        uncertainty_decomposition=uncertainty_decomposition,
        contribution_percent=contribution_percent,
        model_forced_response=model_forced_response,
        period_mean_regional_warming=period_mean_regional_warming,
        annual_regional_anomalies=annual_regional_anomalies,
        prediction_ranges=prediction_ranges,
        signal_to_noise_ratios=signal_to_noise_ratios,
        threshold_exceedance_probabilities=threshold_exceedance_probabilities,
        regional_temporal_summary=regional_temporal_summary,
        bootstrap_confidence_intervals=bootstrap_confidence_intervals,
        balanced_20_member_sensitivity=balanced_20_member_sensitivity,
        region_names=region_names,
    )
