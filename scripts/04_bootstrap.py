from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Hierarchical bootstrap for uncertainty components")
    parser.add_argument("--indicators", default="data/processed/indicators.csv")
    parser.add_argument("--n-boot", type=int, default=1000)
    parser.add_argument("--balanced-iter", type=int, default=200)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default="tables/bootstrap_ci.csv")
    parser.add_argument("--replicates-output", default="data/interim/bootstrap_replicates.csv")
    parser.add_argument("--balanced-output", default="tables/balanced20_sensitivity.csv")
    parser.add_argument("--validation-output", default="tables/bootstrap_validation.csv")
    return parser.parse_args()


def estimate_components(sample: pd.DataFrame) -> dict[str, float]:
    model_means = sample.groupby("model", dropna=False)["value"].mean()
    model_vars = sample.groupby("model", dropna=False)["value"].var(ddof=1).fillna(0.0)

    u_internal = float(model_vars.mean()) if not model_vars.empty else np.nan
    u_model = float(model_means.var(ddof=1)) if len(model_means) > 1 else 0.0
    u_total = u_internal + u_model if not np.isnan(u_internal) else np.nan
    c_internal = float(u_internal / u_total) if u_total and not np.isnan(u_total) and u_total > 0 else np.nan
    c_model = float(u_model / u_total) if u_total and not np.isnan(u_total) and u_total > 0 else np.nan

    return {
        "U_internal": u_internal,
        "U_model": u_model,
        "U_total": u_total,
        "C_internal": c_internal,
        "C_model": c_model,
        "n_models": float(model_means.shape[0]),
    }


def hierarchical_bootstrap(group: pd.DataFrame, n_boot: int, rng: np.random.Generator) -> pd.DataFrame:
    models = list(group["model"].dropna().astype(str).unique())
    if not models:
        return pd.DataFrame()

    rows: list[dict[str, float]] = []
    for boot_id in range(1, n_boot + 1):
        sampled_models = rng.choice(models, size=len(models), replace=True)
        pieces: list[pd.DataFrame] = []
        for model in sampled_models:
            model_rows = group[group["model"] == model]
            if model_rows.empty:
                continue
            sampled_members = model_rows.sample(
                n=len(model_rows),
                replace=True,
                random_state=int(rng.integers(0, 2**31 - 1)),
            )
            pieces.append(sampled_members)

        if not pieces:
            continue

        sample_df = pd.concat(pieces, ignore_index=True)
        metrics = estimate_components(sample_df)
        metrics["boot_id"] = float(boot_id)
        rows.append(metrics)

    return pd.DataFrame(rows)


def summarize_ci(df: pd.DataFrame, region: str, period: str) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()

    metrics = ["U_internal", "U_model", "U_total", "C_internal", "C_model"]
    out_rows = []
    for metric in metrics:
        values = df[metric].dropna().to_numpy()
        if values.size == 0:
            continue
        out_rows.append(
            {
                "region": region,
                "period": period,
                "metric": metric,
                "p2_5": float(np.percentile(values, 2.5)),
                "p50": float(np.percentile(values, 50.0)),
                "p97_5": float(np.percentile(values, 97.5)),
                "n_boot": int(values.size),
            }
        )
    return pd.DataFrame(out_rows)


def balanced20_sensitivity(group: pd.DataFrame, n_iter: int, rng: np.random.Generator) -> pd.DataFrame:
    models = list(group["model"].dropna().astype(str).unique())
    if not models:
        return pd.DataFrame()

    rows: list[dict[str, float]] = []
    for iter_id in range(1, n_iter + 1):
        pieces: list[pd.DataFrame] = []
        for model in models:
            model_rows = group[group["model"] == model]
            if model_rows.empty:
                continue
            replace = model_rows.shape[0] < 20
            sampled = model_rows.sample(n=20, replace=replace, random_state=int(rng.integers(0, 2**31 - 1)))
            pieces.append(sampled)

        if not pieces:
            continue

        sample_df = pd.concat(pieces, ignore_index=True)
        metrics = estimate_components(sample_df)
        metrics["iter_id"] = float(iter_id)
        rows.append(metrics)

    return pd.DataFrame(rows)


def summarize_balanced(
    full_metrics: dict[str, float],
    balanced_df: pd.DataFrame,
    region: str,
    period: str,
) -> dict[str, object]:
    out: dict[str, object] = {
        "region": region,
        "period": period,
        "full_U_internal": full_metrics.get("U_internal", np.nan),
        "full_U_model": full_metrics.get("U_model", np.nan),
        "full_U_total": full_metrics.get("U_total", np.nan),
        "full_C_internal": full_metrics.get("C_internal", np.nan),
        "full_C_model": full_metrics.get("C_model", np.nan),
        "balanced_n_iter": int(balanced_df.shape[0]),
    }

    metrics = ["U_internal", "U_model", "U_total", "C_internal", "C_model"]
    for metric in metrics:
        values = balanced_df[metric].dropna() if not balanced_df.empty else pd.Series(dtype=float)
        mean_value = float(values.mean()) if not values.empty else np.nan
        out[f"balanced20_mean_{metric}"] = mean_value
        out[f"delta_{metric}"] = mean_value - float(full_metrics.get(metric, np.nan)) if not np.isnan(mean_value) else np.nan

    return out


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    indicators_path = Path(args.indicators)
    output_path = Path(args.output)
    replicates_path = Path(args.replicates_output)
    balanced_path = Path(args.balanced_output)
    validation_path = Path(args.validation_output)

    if not indicators_path.exists():
        raise FileNotFoundError(f"Indicators file not found: {indicators_path}")

    indicators = pd.read_csv(indicators_path)
    required = {"model", "member", "region", "period", "value"}
    missing = required.difference(indicators.columns)
    if missing:
        raise ValueError(f"Indicators file is missing required columns: {sorted(missing)}")

    indicators = indicators.dropna(subset=["model", "region", "period", "value"]).copy()

    if indicators.empty:
        logging.warning("Indicator table is empty. Writing empty bootstrap output.")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        replicates_path.parent.mkdir(parents=True, exist_ok=True)
        balanced_path.parent.mkdir(parents=True, exist_ok=True)
        validation_path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(columns=["region", "period", "metric", "p2_5", "p50", "p97_5", "n_boot"]).to_csv(output_path, index=False)
        pd.DataFrame(columns=["region", "period", "boot_id", "U_internal", "U_model", "U_total", "C_internal", "C_model", "n_models"]).to_csv(replicates_path, index=False)
        pd.DataFrame().to_csv(balanced_path, index=False)
        pd.DataFrame(columns=["region", "period", "status", "requested_boot", "generated_boot", "requested_balanced_iter", "generated_balanced_iter", "message"]).to_csv(validation_path, index=False)
        return

    rng = np.random.default_rng(args.seed)
    summaries: list[pd.DataFrame] = []
    replicate_blocks: list[pd.DataFrame] = []
    balanced_rows: list[dict[str, object]] = []
    validation_rows: list[dict[str, object]] = []

    for (region, period), group in indicators.groupby(["region", "period"], dropna=False):
        region_str = str(region)
        period_str = str(period)

        full_metrics = estimate_components(group)
        boot = hierarchical_bootstrap(group, args.n_boot, rng)
        if not boot.empty:
            boot = boot.rename(columns={"boot_id": "boot_id"})
            boot.insert(0, "period", period_str)
            boot.insert(0, "region", region_str)
            replicate_blocks.append(boot)

        summary = summarize_ci(boot, region_str, period_str)
        if not summary.empty:
            summaries.append(summary)

        balanced_df = balanced20_sensitivity(group, args.balanced_iter, rng)
        balanced_rows.append(summarize_balanced(full_metrics, balanced_df, region_str, period_str))

        if boot.shape[0] == 0:
            status = "no_bootstrap_samples"
            message = "No bootstrap samples were generated for this region-period group"
        elif group["model"].nunique() < 2:
            status = "single_model_only"
            message = "Bootstrap ran with one model; model variance remains zero"
        else:
            status = "ok"
            message = "Bootstrap and balanced sensitivity computed"

        validation_rows.append(
            {
                "region": region_str,
                "period": period_str,
                "status": status,
                "requested_boot": int(args.n_boot),
                "generated_boot": int(boot.shape[0]),
                "requested_balanced_iter": int(args.balanced_iter),
                "generated_balanced_iter": int(balanced_df.shape[0]),
                "message": message,
            }
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    replicates_path.parent.mkdir(parents=True, exist_ok=True)
    balanced_path.parent.mkdir(parents=True, exist_ok=True)
    validation_path.parent.mkdir(parents=True, exist_ok=True)

    if summaries:
        pd.concat(summaries, ignore_index=True).to_csv(output_path, index=False)
    else:
        pd.DataFrame(columns=["region", "period", "metric", "p2_5", "p50", "p97_5", "n_boot"]).to_csv(output_path, index=False)

    if replicate_blocks:
        replicates = pd.concat(replicate_blocks, ignore_index=True)
        replicates = replicates[["region", "period", "boot_id", "U_internal", "U_model", "U_total", "C_internal", "C_model", "n_models"]]
        replicates.to_csv(replicates_path, index=False)
    else:
        pd.DataFrame(columns=["region", "period", "boot_id", "U_internal", "U_model", "U_total", "C_internal", "C_model", "n_models"]).to_csv(replicates_path, index=False)

    pd.DataFrame(balanced_rows).to_csv(balanced_path, index=False)
    pd.DataFrame(validation_rows).to_csv(validation_path, index=False)

    logging.info("Wrote bootstrap CI table to %s", output_path)
    logging.info("Wrote bootstrap replicate intermediate output to %s", replicates_path)
    logging.info("Wrote balanced-20 sensitivity summary to %s", balanced_path)
    logging.info("Wrote bootstrap validation summary to %s", validation_path)


if __name__ == "__main__":
    main()
