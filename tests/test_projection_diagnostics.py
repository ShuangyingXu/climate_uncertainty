import numpy as np
import pandas as pd

from climate_uncertainty.step06_projection_diagnostics.prediction_ranges import (
    compute_prediction_ranges,
)


def _build_forced_response(multimodel_mean: float) -> pd.DataFrame:
    rows = []
    for model in (
        "ACCESS-ESM1-5",
        "CanESM5",
        "CESM2(CMIP6)",
        "E3SMv2",
        "MPI-ESM1-2-LR",
    ):
        rows.append(
            {
                "model": model,
                "region": "NEU",
                "period_id": "P1",
                "period": "2021-2040",
                "baseline_period": "1995-2014",
                "multimodel_mean_warming": multimodel_mean,
            }
        )
    return pd.DataFrame(rows)


def test_prediction_ranges_use_equal_model_weighted_mixture_quantiles() -> None:
    period_mean = pd.DataFrame(
        [
            {"model": "ACCESS-ESM1-5", "member": "r1", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 0.0},
            {"model": "ACCESS-ESM1-5", "member": "r2", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 10.0},
            {"model": "CanESM5", "member": "r1", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 10.0},
            {"model": "CESM2(CMIP6)", "member": "r1", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 0.0},
            {"model": "CESM2(CMIP6)", "member": "r2", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 0.0},
            {"model": "CESM2(CMIP6)", "member": "r3", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 0.0},
            {"model": "CESM2(CMIP6)", "member": "r4", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 0.0},
            {"model": "E3SMv2", "member": "r1", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 10.0},
            {"model": "MPI-ESM1-2-LR", "member": "r1", "region": "NEU", "period_id": "P1", "period": "2021-2040", "baseline_period": "1995-2014", "period_mean_jja_warming": 10.0},
        ]
    )
    forced_response = _build_forced_response(multimodel_mean=6.0)

    result = compute_prediction_ranges(period_mean, forced_response)
    row = result.iloc[0]

    # Equal model weights should prevent CESM2's larger member count from forcing median to 0.
    assert row["quantile_05"] == 0.0
    assert row["quantile_50"] == 10.0
    assert row["quantile_95"] == 10.0
    assert row["prediction_range_90_width"] == 10.0

    pooled_unweighted_q50 = float(np.quantile(period_mean["period_mean_jja_warming"].to_numpy(), 0.50))
    assert pooled_unweighted_q50 == 0.0
    assert row["quantile_50"] != pooled_unweighted_q50
