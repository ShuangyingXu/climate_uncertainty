from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compute internal and model uncertainty components")
    parser.add_argument("--indicators", default="data/processed/indicators.csv")
    parser.add_argument("--model-forced", default="data/processed/model_forced_response.csv")
    parser.add_argument("--multimodel-forced", default="data/processed/multimodel_forced_response.csv")
    parser.add_argument("--output", default="tables/uncertainty_components.csv")
    parser.add_argument("--snr-output", default="tables/snr_metrics.csv")
    parser.add_argument("--model-snr-output", default="data/interim/model_snr_internal.csv")
    parser.add_argument("--model-details-output", default="data/interim/model_period_stats.csv")
    parser.add_argument("--validation-output", default="tables/uncertainty_validation.csv")
    return parser.parse_args()


def model_level_stats(df: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for (region, period, model), subset in df.groupby(["region", "period", "model"], dropna=False):
        values = subset["value"].dropna()
        n_members = int(values.shape[0])
        if n_members == 0:
            mean_value = np.nan
            internal_variance = np.nan
            status = "no_valid_members"
        else:
            mean_value = float(values.mean())
            internal_variance = float(values.var(ddof=1)) if n_members > 1 else 0.0
            status = "ok"
        rows.append(
            {
                "region": str(region),
                "period": str(period),
                "model": str(model),
                "n_members": n_members,
                "model_mean": mean_value,
                "internal_variance": internal_variance,
                "status": status,
            }
        )
    return pd.DataFrame(rows)


def compute_components(model_stats: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    component_rows: list[dict[str, object]] = []
    validation_rows: list[dict[str, object]] = []

    for (region, period), subset in model_stats.groupby(["region", "period"], dropna=False):
        valid = subset[(subset["status"] == "ok") & subset["model_mean"].notna()].copy()
        n_models = int(valid.shape[0])
        n_members_total = int(valid["n_members"].sum()) if n_models > 0 else 0

        if n_models == 0:
            u_internal = np.nan
            u_model = np.nan
            u_total = np.nan
            c_internal = np.nan
            c_model = np.nan
            status = "no_valid_models"
            message = "No models with valid indicator values"
        else:
            u_internal = float(valid["internal_variance"].mean())
            u_model = float(valid["model_mean"].var(ddof=1)) if n_models > 1 else 0.0
            u_total = u_internal + u_model
            c_internal = float(u_internal / u_total) if u_total > 0 else np.nan
            c_model = float(u_model / u_total) if u_total > 0 else np.nan

            if n_models < 2:
                status = "single_model_only"
                message = "Model uncertainty set to 0 because only one model is available"
            else:
                status = "ok"
                message = "Computed from model-level means and within-model variances"

        component_rows.append(
            {
                "region": str(region),
                "period": str(period),
                "U_internal": u_internal,
                "U_model": u_model,
                "U_total": u_total,
                "C_internal": c_internal,
                "C_model": c_model,
                "n_models": n_models,
                "n_members_total": n_members_total,
            }
        )
        validation_rows.append(
            {
                "region": str(region),
                "period": str(period),
                "status": status,
                "n_models": n_models,
                "n_members_total": n_members_total,
                "message": message,
            }
        )

    components = pd.DataFrame(component_rows)
    validation = pd.DataFrame(validation_rows)
    return components, validation


def pick_signal_column(df: pd.DataFrame, candidates: list[str]) -> str:
    for col in candidates:
        if col in df.columns:
            return col
    raise ValueError(f"None of the expected signal columns exist: {candidates}")


def sigma_from_variance(variance: pd.Series) -> pd.Series:
    return np.sqrt(variance.where(variance >= 0.0, np.nan))


def compute_snr_metrics(components: pd.DataFrame, multimodel_forced: pd.DataFrame) -> pd.DataFrame:
    if components.empty:
        return pd.DataFrame(
            columns=[
                "region",
                "period",
                "signal_mean",
                "sigma_internal",
                "sigma_model",
                "sigma_total",
                "snr_internal",
                "snr_total",
            ]
        )

    signal_col = pick_signal_column(
        multimodel_forced,
        ["multi_model_forced_response_k", "multi_model_forced_response_c"],
    )
    forced = multimodel_forced[["region", "period", signal_col]].copy()
    forced = forced.rename(columns={signal_col: "signal_mean"})

    merged = components.merge(forced, on=["region", "period"], how="left")
    merged["sigma_internal"] = sigma_from_variance(merged["U_internal"])
    merged["sigma_model"] = sigma_from_variance(merged["U_model"])
    merged["sigma_total"] = sigma_from_variance(merged["U_total"])
    merged["snr_internal"] = np.where(
        merged["sigma_internal"] > 0,
        np.abs(merged["signal_mean"]) / merged["sigma_internal"],
        np.nan,
    )
    merged["snr_total"] = np.where(
        merged["sigma_total"] > 0,
        np.abs(merged["signal_mean"]) / merged["sigma_total"],
        np.nan,
    )

    return merged[
        [
            "region",
            "period",
            "signal_mean",
            "sigma_internal",
            "sigma_model",
            "sigma_total",
            "snr_internal",
            "snr_total",
        ]
    ].sort_values(["region", "period"]).reset_index(drop=True)


def compute_model_specific_snr(model_forced: pd.DataFrame, model_stats: pd.DataFrame) -> pd.DataFrame:
    if model_forced.empty or model_stats.empty:
        return pd.DataFrame(
            columns=[
                "model",
                "region",
                "period",
                "signal_model_mean",
                "sigma_internal_model",
                "snr_internal_model",
                "n_members",
                "model_status",
            ]
        )

    signal_col = pick_signal_column(model_forced, ["forced_response_k", "forced_response_c"])
    forced = model_forced[["model", "region", "period", signal_col, "status"]].copy()
    forced = forced.rename(columns={signal_col: "signal_model_mean", "status": "model_status"})

    merged = forced.merge(
        model_stats[["model", "region", "period", "n_members", "internal_variance"]],
        on=["model", "region", "period"],
        how="inner",
    )
    merged["sigma_internal_model"] = sigma_from_variance(merged["internal_variance"])
    merged["snr_internal_model"] = np.where(
        merged["sigma_internal_model"] > 0,
        np.abs(merged["signal_model_mean"]) / merged["sigma_internal_model"],
        np.nan,
    )

    return merged[
        [
            "model",
            "region",
            "period",
            "signal_model_mean",
            "sigma_internal_model",
            "snr_internal_model",
            "n_members",
            "model_status",
        ]
    ].sort_values(["model", "region", "period"]).reset_index(drop=True)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    input_path = Path(args.indicators)
    model_forced_path = Path(args.model_forced)
    multimodel_forced_path = Path(args.multimodel_forced)
    output_path = Path(args.output)
    snr_output_path = Path(args.snr_output)
    model_snr_output_path = Path(args.model_snr_output)
    model_details_path = Path(args.model_details_output)
    validation_path = Path(args.validation_output)

    if not input_path.exists():
        raise FileNotFoundError(f"Indicators file not found: {input_path}")
    if not model_forced_path.exists():
        raise FileNotFoundError(f"Model forced-response file not found: {model_forced_path}")
    if not multimodel_forced_path.exists():
        raise FileNotFoundError(f"Multi-model forced-response file not found: {multimodel_forced_path}")

    indicators = pd.read_csv(input_path)
    model_forced = pd.read_csv(model_forced_path)
    multimodel_forced = pd.read_csv(multimodel_forced_path)

    required = {"model", "member", "region", "period", "value"}
    missing = required.difference(indicators.columns)
    if missing:
        raise ValueError(f"Indicators file is missing required columns: {sorted(missing)}")

    if indicators.empty:
        logging.warning("Indicator table is empty. Writing empty uncertainty outputs.")

    model_stats = model_level_stats(indicators)
    components, validation = compute_components(model_stats)
    snr_metrics = compute_snr_metrics(components, multimodel_forced)
    model_specific_snr = compute_model_specific_snr(model_forced, model_stats)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    snr_output_path.parent.mkdir(parents=True, exist_ok=True)
    model_snr_output_path.parent.mkdir(parents=True, exist_ok=True)
    model_details_path.parent.mkdir(parents=True, exist_ok=True)
    validation_path.parent.mkdir(parents=True, exist_ok=True)

    components = components[
        [
            "region",
            "period",
            "U_internal",
            "U_model",
            "U_total",
            "C_internal",
            "C_model",
            "n_models",
            "n_members_total",
        ]
    ] if not components.empty else pd.DataFrame(
        columns=[
            "region",
            "period",
            "U_internal",
            "U_model",
            "U_total",
            "C_internal",
            "C_model",
            "n_models",
            "n_members_total",
        ]
    )

    model_stats = model_stats[
        ["region", "period", "model", "n_members", "model_mean", "internal_variance", "status"]
    ] if not model_stats.empty else pd.DataFrame(
        columns=["region", "period", "model", "n_members", "model_mean", "internal_variance", "status"]
    )

    snr_metrics = snr_metrics[
        [
            "region",
            "period",
            "signal_mean",
            "sigma_internal",
            "sigma_model",
            "sigma_total",
            "snr_internal",
            "snr_total",
        ]
    ] if not snr_metrics.empty else pd.DataFrame(
        columns=[
            "region",
            "period",
            "signal_mean",
            "sigma_internal",
            "sigma_model",
            "sigma_total",
            "snr_internal",
            "snr_total",
        ]
    )

    model_specific_snr = model_specific_snr[
        [
            "model",
            "region",
            "period",
            "signal_model_mean",
            "sigma_internal_model",
            "snr_internal_model",
            "n_members",
            "model_status",
        ]
    ] if not model_specific_snr.empty else pd.DataFrame(
        columns=[
            "model",
            "region",
            "period",
            "signal_model_mean",
            "sigma_internal_model",
            "snr_internal_model",
            "n_members",
            "model_status",
        ]
    )

    validation = validation[
        ["region", "period", "status", "n_models", "n_members_total", "message"]
    ] if not validation.empty else pd.DataFrame(
        columns=["region", "period", "status", "n_models", "n_members_total", "message"]
    )

    components.to_csv(output_path, index=False)
    model_stats.to_csv(model_details_path, index=False)
    snr_metrics.to_csv(snr_output_path, index=False)
    model_specific_snr.to_csv(model_snr_output_path, index=False)
    validation.to_csv(validation_path, index=False)

    logging.info("Wrote uncertainty components to %s", output_path)
    logging.info("Wrote model-level intermediate stats to %s", model_details_path)
    logging.info("Wrote SNR diagnostics to %s", snr_output_path)
    logging.info("Wrote model-specific internal SNR diagnostics to %s", model_snr_output_path)
    logging.info("Wrote uncertainty validation summary to %s", validation_path)


if __name__ == "__main__":
    main()
