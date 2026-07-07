from __future__ import annotations

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd
import regionmask
import xarray as xr
import yaml


BASELINE_START = 1981
BASELINE_END = 2010
FUTURE_PERIODS = [
    ("2011-2040", 2011, 2040),
    ("2041-2070", 2041, 2070),
    ("2071-2099", 2071, 2099),
]
TAS_PERIODS = [
    ("1981-2010", 1981, 2010),
    ("2011-2040", 2011, 2040),
    ("2041-2070", 2041, 2070),
    ("2071-2099", 2071, 2099),
]
FORCED_RESPONSE_PERIODS = [
    ("2011-2040", 2011, 2040),
    ("2041-2070", 2041, 2070),
    ("2071-2099", 2071, 2099),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compute regional JJA indicators from MMLEAv2 data")
    parser.add_argument("--manifest", default="metadata/data_manifest.csv")
    parser.add_argument("--regions", default="metadata/regions.yml")
    parser.add_argument("--output", default="data/processed/indicators.csv")
    parser.add_argument("--interim-output", default="data/interim/regional_jja_annual.csv")
    parser.add_argument("--grid-cells-output", default="data/interim/region_grid_cells.csv")
    parser.add_argument("--period-tas-output", default="data/interim/regional_period_tas.csv")
    parser.add_argument("--model-forced-output", default="data/processed/model_forced_response.csv")
    parser.add_argument("--multimodel-forced-output", default="data/processed/multimodel_forced_response.csv")
    parser.add_argument("--validation-output", default="tables/indicator_validation.csv")
    return parser.parse_args()


def load_regions(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}
    return config.get("regions", [])


def infer_lat_lon_names(ds: xr.Dataset) -> tuple[str, str]:
    lat_candidates = ["lat", "latitude", "nav_lat", "y"]
    lon_candidates = ["lon", "longitude", "nav_lon", "x"]

    lat_name = next((name for name in lat_candidates if name in ds.coords or name in ds.variables), None)
    lon_name = next((name for name in lon_candidates if name in ds.coords or name in ds.variables), None)

    if lat_name is None or lon_name is None:
        raise ValueError("Could not infer latitude/longitude coordinate names")

    return lat_name, lon_name


def normalize_longitude(ds: xr.Dataset, lon_name: str) -> xr.Dataset:
    lon = ds[lon_name]
    if float(lon.max()) > 180.0:
        lon_new = ((lon + 180.0) % 360.0) - 180.0
        ds = ds.assign_coords({lon_name: lon_new}).sortby(lon_name)
    return ds


def validate_regions(regions: list[dict]) -> list[dict]:
    valid: list[dict] = []
    for region in regions:
        method = str(region.get("method", "")).strip()
        ar6_id = str(region.get("ar6_id", "")).strip().upper()
        region_id = str(region.get("id", "")).strip()

        if not region_id:
            logging.warning("Skipping region with empty 'id': %s", region)
            continue
        if method != "ipcc_ar6_land":
            logging.warning("Skipping region '%s': unsupported method '%s'", region_id, method)
            continue
        if not ar6_id:
            logging.warning("Skipping region '%s': missing ar6_id", region_id)
            continue
        valid.append({"id": region_id, "ar6_id": ar6_id})
    return valid


def resolve_manifest_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent.parent / path).resolve()


def period_mean(series: xr.DataArray, start_year: int, end_year: int) -> tuple[float | None, int, int]:
    years = series["year"]
    values = series.where((years >= start_year) & (years <= end_year), drop=True)
    available = int(values.count().item())
    expected = end_year - start_year + 1
    if available != expected:
        return None, available, expected
    return float(values.mean(skipna=True).item()), available, expected


def kelvin_to_celsius(value_k: float | None) -> float | None:
    if value_k is None:
        return None
    return value_k - 273.15


def extract_region_grid_cells(
    region_mask: xr.DataArray,
    ds: xr.Dataset,
    lat_name: str,
    lon_name: str,
    region_id: str,
) -> list[dict[str, object]]:
    mask_values = np.asarray(region_mask.values)
    if mask_values.ndim != 2:
        return []

    y_idx, x_idx = np.where(mask_values)
    if y_idx.size == 0:
        return []

    lat_values = np.asarray(ds[lat_name].values)
    lon_values = np.asarray(ds[lon_name].values)
    rows: list[dict[str, object]] = []

    for y, x in zip(y_idx, x_idx):
        if lat_values.ndim == 1 and lon_values.ndim == 1:
            lat = float(lat_values[y])
            lon = float(lon_values[x])
        elif lat_values.ndim == 2 and lon_values.ndim == 2:
            lat = float(lat_values[y, x])
            lon = float(lon_values[y, x])
        elif lat_values.ndim == 2 and lon_values.ndim == 1:
            lat = float(lat_values[y, x])
            lon = float(lon_values[x])
        elif lat_values.ndim == 1 and lon_values.ndim == 2:
            lat = float(lat_values[y])
            lon = float(lon_values[y, x])
        else:
            continue

        rows.append(
            {
                "region": region_id,
                "grid_y": int(y),
                "grid_x": int(x),
                "lat": lat,
                "lon": lon,
            }
        )

    return rows


def aggregate_forced_responses(member_forced: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    model_columns = [
        "model",
        "region",
        "period",
        "forced_response_k",
        "forced_response_c",
        "n_members_total",
        "n_members_used",
        "status",
    ]
    multimodel_columns = [
        "region",
        "period",
        "multi_model_forced_response_k",
        "multi_model_forced_response_c",
        "n_models_total",
        "n_models_used",
        "status",
    ]

    if member_forced.empty:
        return pd.DataFrame(columns=model_columns), pd.DataFrame(columns=multimodel_columns)

    model_rows: list[dict[str, object]] = []
    for (model, region, period), subset in member_forced.groupby(["model", "region", "period"], dropna=False):
        valid = subset[(subset["status"] == "ok") & subset["forced_response_k"].notna()]
        n_total = int(subset.shape[0])
        n_used = int(valid.shape[0])

        if n_used == 0:
            forced_k = np.nan
            status = "no_valid_members"
        else:
            forced_k = float(valid["forced_response_k"].mean())
            status = "ok"

        model_rows.append(
            {
                "model": str(model),
                "region": str(region),
                "period": str(period),
                "forced_response_k": forced_k,
                "forced_response_c": forced_k,
                "n_members_total": n_total,
                "n_members_used": n_used,
                "status": status,
            }
        )

    model_df = pd.DataFrame(model_rows, columns=model_columns)

    multimodel_rows: list[dict[str, object]] = []
    for (region, period), subset in model_df.groupby(["region", "period"], dropna=False):
        valid = subset[(subset["status"] == "ok") & subset["forced_response_k"].notna()]
        n_models_total = int(subset.shape[0])
        n_models_used = int(valid.shape[0])

        if n_models_used == 0:
            forced_k = np.nan
            status = "no_valid_models"
        else:
            # Equal model weighting: average model-level forced responses.
            forced_k = float(valid["forced_response_k"].mean())
            status = "ok"

        multimodel_rows.append(
            {
                "region": str(region),
                "period": str(period),
                "multi_model_forced_response_k": forced_k,
                "multi_model_forced_response_c": forced_k,
                "n_models_total": n_models_total,
                "n_models_used": n_models_used,
                "status": status,
            }
        )

    multimodel_df = pd.DataFrame(multimodel_rows, columns=multimodel_columns)
    return model_df, multimodel_df


def records_for_member(
    member_rows: pd.DataFrame,
    manifest_path: Path,
    regions: list[dict],
    grid_regions_written: set[str],
) -> tuple[
    list[dict[str, object]],
    list[dict[str, object]],
    list[dict[str, object]],
    list[dict[str, object]],
    list[dict[str, object]],
    list[dict[str, object]],
]:
    indicator_rows: list[dict[str, object]] = []
    validation_rows: list[dict[str, object]] = []
    interim_rows: list[dict[str, object]] = []
    period_tas_rows: list[dict[str, object]] = []
    member_forced_rows: list[dict[str, object]] = []
    grid_rows: list[dict[str, object]] = []

    if member_rows.empty:
        return indicator_rows, validation_rows, interim_rows, period_tas_rows, member_forced_rows, grid_rows

    model = str(member_rows.iloc[0].get("model", "")).strip()
    member = str(member_rows.iloc[0].get("member", "")).strip()

    member_paths: list[str] = []
    for _, source_row in member_rows.iterrows():
        resolved = resolve_manifest_path(str(source_row.get("path", "")).strip(), manifest_path)
        member_paths.append(str(resolved.as_posix()))
    member_path_summary = ";".join(sorted(set(member_paths)))

    def add_failure(region_id: str, status: str, message: str, baseline_available: int = 0) -> None:
        for period_name, period_start, period_end in FUTURE_PERIODS:
            indicator_rows.append(
                {
                    "model": model,
                    "member": member,
                    "region": region_id,
                    "period": period_name,
                    "value": np.nan,
                }
            )
            validation_rows.append(
                {
                    "model": model,
                    "member": member,
                    "region": region_id,
                    "period": period_name,
                    "path": member_path_summary,
                    "status": status,
                    "baseline_years_available": baseline_available,
                    "baseline_years_expected": BASELINE_END - BASELINE_START + 1,
                    "future_years_available": 0,
                    "future_years_expected": period_end - period_start + 1,
                    "message": message,
                }
            )

        for period_name, start, end in TAS_PERIODS:
            period_tas_rows.append(
                {
                    "model": model,
                    "member": member,
                    "region": region_id,
                    "period": period_name,
                    "start_year": start,
                    "end_year": end,
                    "tas_jja_mean_k": np.nan,
                    "tas_jja_mean_c": np.nan,
                    "years_available": baseline_available if period_name == "1981-2010" else 0,
                    "years_expected": end - start + 1,
                    "status": status,
                    "path": member_path_summary,
                }
            )

        for period_name, _, _ in FORCED_RESPONSE_PERIODS:
            member_forced_rows.append(
                {
                    "model": model,
                    "member": member,
                    "region": region_id,
                    "period": period_name,
                    "forced_response_k": np.nan,
                    "forced_response_c": np.nan,
                    "status": status,
                    "path": member_path_summary,
                }
            )
    sources: list[dict[str, object]] = []
    source_errors: list[str] = []
    ar6_land = regionmask.defined_regions.ar6.land
    region_lookup = {abbr.upper(): i for i, abbr in enumerate(ar6_land.abbrevs)}

    for _, source_row in member_rows.iterrows():
        variable = str(source_row.get("variable", "tas") or "tas").strip().lower()
        path = resolve_manifest_path(str(source_row.get("path", "")).strip(), manifest_path)

        if variable != "tas":
            source_errors.append(f"{path.as_posix()}: invalid manifest variable '{variable}'")
            continue
        if not path.exists():
            source_errors.append(f"{path.as_posix()}: file not found")
            continue

        try:
            ds = xr.open_dataset(path)
        except Exception as exc:  # noqa: BLE001
            source_errors.append(f"{path.as_posix()}: failed to open ({exc})")
            continue

        try:
            if "tas" not in ds.data_vars:
                available = ", ".join(sorted(str(v) for v in ds.data_vars))
                source_errors.append(f"{path.as_posix()}: tas not found. Available variables: {available}")
                ds.close()
                continue

            lat_name, lon_name = infer_lat_lon_names(ds)
            ds = normalize_longitude(ds, lon_name)
            data = ds["tas"].squeeze(drop=True)

            if "time" not in data.dims:
                source_errors.append(f"{path.as_posix()}: tas has no time dimension")
                ds.close()
                continue

            if lat_name not in data.dims or lon_name not in data.dims:
                source_errors.append(
                    f"{path.as_posix()}: tas dims {tuple(data.dims)} missing expected {lat_name}/{lon_name}"
                )
                ds.close()
                continue

            jja = data.where(data["time"].dt.month.isin([6, 7, 8]), drop=True).groupby("time.year").mean("time")
            mask3d = ar6_land.mask_3D(ds[lon_name], ds[lat_name])
            lat_weights = np.cos(np.deg2rad(ds[lat_name]))

            sources.append(
                {
                    "path": str(path.as_posix()),
                    "dataset": ds,
                    "jja": jja,
                    "mask3d": mask3d,
                    "lat_weights": lat_weights,
                    "lat_name": lat_name,
                    "lon_name": lon_name,
                }
            )
        except Exception as exc:  # noqa: BLE001
            source_errors.append(f"{path.as_posix()}: failed to process ({exc})")
            ds.close()

    if not sources:
        message = "No valid files for this model/member"
        if source_errors:
            message = f"{message}. " + " | ".join(source_errors)
        for region in regions:
            add_failure(region["id"], "no_valid_file_for_member", message)
        return indicator_rows, validation_rows, interim_rows, period_tas_rows, member_forced_rows, grid_rows

    try:
        for region in regions:
            region_id = region["id"]
            ar6_id = region["ar6_id"]

            if ar6_id not in region_lookup:
                add_failure(region_id, "unknown_ar6_region", f"Region '{ar6_id}' is not in regionmask AR6 land set")
                continue

            annual_rows: list[dict[str, object]] = []
            for source in sources:
                source_path = str(source["path"])
                source_ds = source["dataset"]
                source_jja = source["jja"]
                source_mask3d = source["mask3d"]
                source_lat_weights = source["lat_weights"]
                source_lat_name = str(source["lat_name"])
                source_lon_name = str(source["lon_name"])

                region_mask = source_mask3d.isel(region=region_lookup[ar6_id])

                if region_id not in grid_regions_written:
                    grid_rows.extend(
                        extract_region_grid_cells(region_mask, source_ds, source_lat_name, source_lon_name, region_id)
                    )
                    grid_regions_written.add(region_id)

                region_series = source_jja.where(region_mask).weighted(source_lat_weights).mean(
                    dim=(source_lat_name, source_lon_name), skipna=True
                )
                for year, yearly_value in region_series.to_series().dropna().items():
                    annual_rows.append(
                        {
                            "year": int(year),
                            "jja_mean_tas": float(yearly_value),
                            "path": source_path,
                        }
                    )

            if annual_rows:
                annual_df = pd.DataFrame(annual_rows)
                annual_df = annual_df.sort_values(["year", "path"])
                combined = annual_df.groupby("year", as_index=False).agg(
                    jja_mean_tas=("jja_mean_tas", "mean"),
                    path=("path", "first"),
                    n_sources=("path", "nunique"),
                )
                overlap_years = combined.loc[combined["n_sources"] > 1, "year"].tolist()
                if overlap_years:
                    logging.warning(
                        "Model/member %s/%s region %s has overlapping years across files; averaging years: %s",
                        model,
                        member,
                        region_id,
                        overlap_years,
                    )

                for _, combined_row in combined.iterrows():
                    source_path = str(combined_row["path"])
                    if int(combined_row["n_sources"]) > 1:
                        source_path = "multiple_files"
                    interim_rows.append(
                        {
                            "model": model,
                            "member": member,
                            "region": region_id,
                            "year": int(combined_row["year"]),
                            "jja_mean_tas": float(combined_row["jja_mean_tas"]),
                            "path": source_path,
                        }
                    )

                region_series = xr.DataArray(
                    combined["jja_mean_tas"].to_numpy(),
                    coords={"year": combined["year"].to_numpy()},
                    dims=["year"],
                )
            else:
                region_series = xr.DataArray(np.array([], dtype=float), coords={"year": np.array([], dtype=int)}, dims=["year"])

            period_cache: dict[str, tuple[float | None, int, int]] = {}
            for period_name, start, end in TAS_PERIODS:
                mean_value, available, expected = period_mean(region_series, start, end)
                period_cache[period_name] = (mean_value, available, expected)
                period_tas_rows.append(
                    {
                        "model": model,
                        "member": member,
                        "region": region_id,
                        "period": period_name,
                        "start_year": start,
                        "end_year": end,
                        "tas_jja_mean_k": mean_value if mean_value is not None else np.nan,
                        "tas_jja_mean_c": kelvin_to_celsius(mean_value) if mean_value is not None else np.nan,
                        "years_available": available,
                        "years_expected": expected,
                        "status": "ok" if mean_value is not None else "incomplete_period",
                        "path": member_path_summary,
                    }
                )

            baseline_mean, baseline_available, baseline_expected = period_cache["1981-2010"]

            for period_name, _, _ in FORCED_RESPONSE_PERIODS:
                future_mean, _, _ = period_cache[period_name]
                if baseline_mean is None:
                    forced_value = np.nan
                    forced_status = "incomplete_baseline"
                elif future_mean is None:
                    forced_value = np.nan
                    forced_status = "incomplete_period"
                else:
                    forced_value = float(future_mean - baseline_mean)
                    forced_status = "ok"

                member_forced_rows.append(
                    {
                        "model": model,
                        "member": member,
                        "region": region_id,
                        "period": period_name,
                        "forced_response_k": forced_value,
                        "forced_response_c": forced_value,
                        "status": forced_status,
                        "path": member_path_summary,
                    }
                )

            for period_name, period_start, period_end in FUTURE_PERIODS:
                future_mean, future_available, future_expected = period_cache[period_name]

                if baseline_mean is None:
                    value = np.nan
                    status = "incomplete_baseline"
                    message = (
                        f"Baseline {BASELINE_START}-{BASELINE_END} has {baseline_available}/"
                        f"{baseline_expected} years"
                    )
                elif future_mean is None:
                    value = np.nan
                    status = "incomplete_future_period"
                    message = f"Period {period_start}-{period_end} has {future_available}/{future_expected} years"
                else:
                    value = float(future_mean - baseline_mean)
                    status = "ok"
                    message = "Computed successfully"

                indicator_rows.append(
                    {
                        "model": model,
                        "member": member,
                        "region": region_id,
                        "period": period_name,
                        "value": value,
                    }
                )
                validation_rows.append(
                    {
                        "model": model,
                        "member": member,
                        "region": region_id,
                        "period": period_name,
                        "path": member_path_summary,
                        "status": status,
                        "baseline_years_available": baseline_available,
                        "baseline_years_expected": baseline_expected,
                        "future_years_available": future_available,
                        "future_years_expected": future_expected,
                        "message": message,
                    }
                )
    finally:
        for source in sources:
            ds = source.get("dataset")
            if isinstance(ds, xr.Dataset):
                ds.close()

    return indicator_rows, validation_rows, interim_rows, period_tas_rows, member_forced_rows, grid_rows


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    manifest_path = Path(args.manifest)
    regions_path = Path(args.regions)
    output_path = Path(args.output)
    interim_output_path = Path(args.interim_output)
    grid_cells_output_path = Path(args.grid_cells_output)
    period_tas_output_path = Path(args.period_tas_output)
    model_forced_output_path = Path(args.model_forced_output)
    multimodel_forced_output_path = Path(args.multimodel_forced_output)
    validation_output_path = Path(args.validation_output)

    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest not found: {manifest_path}")
    if not regions_path.exists():
        raise FileNotFoundError(f"Region config not found: {regions_path}")

    manifest = pd.read_csv(manifest_path)
    required_columns = {"model", "scenario", "member", "variable", "start_year", "end_year", "path"}
    missing_columns = required_columns - set(manifest.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Manifest is missing required columns: {missing}")

    regions = validate_regions(load_regions(regions_path))

    if manifest.empty:
        logging.warning("Manifest is empty. Writing empty indicator and validation outputs.")

    if not regions:
        logging.warning("No valid AR6 regions configured in %s", regions_path)

    indicator_columns = ["model", "member", "region", "period", "value"]
    validation_columns = [
        "model",
        "member",
        "region",
        "period",
        "path",
        "status",
        "baseline_years_available",
        "baseline_years_expected",
        "future_years_available",
        "future_years_expected",
        "message",
    ]
    interim_columns = ["model", "member", "region", "year", "jja_mean_tas", "path"]
    grid_columns = ["region", "grid_y", "grid_x", "lat", "lon"]
    period_tas_columns = [
        "model",
        "member",
        "region",
        "period",
        "start_year",
        "end_year",
        "tas_jja_mean_k",
        "tas_jja_mean_c",
        "years_available",
        "years_expected",
        "status",
        "path",
    ]
    member_forced_columns = [
        "model",
        "member",
        "region",
        "period",
        "forced_response_k",
        "forced_response_c",
        "status",
        "path",
    ]

    indicator_rows: list[dict[str, object]] = []
    validation_rows: list[dict[str, object]] = []
    interim_rows: list[dict[str, object]] = []
    grid_rows: list[dict[str, object]] = []
    period_tas_rows: list[dict[str, object]] = []
    member_forced_rows: list[dict[str, object]] = []

    if not manifest.empty and regions:
        grid_regions_written: set[str] = set()
        for (_, _), member_rows in manifest.groupby(["model", "member"], sort=True, dropna=False):
            (
                file_indicator_rows,
                file_validation_rows,
                file_interim_rows,
                file_period_tas_rows,
                file_member_forced_rows,
                file_grid_rows,
            ) = records_for_member(
                member_rows=member_rows,
                manifest_path=manifest_path,
                regions=regions,
                grid_regions_written=grid_regions_written,
            )
            indicator_rows.extend(file_indicator_rows)
            validation_rows.extend(file_validation_rows)
            interim_rows.extend(file_interim_rows)
            period_tas_rows.extend(file_period_tas_rows)
            member_forced_rows.extend(file_member_forced_rows)
            grid_rows.extend(file_grid_rows)

    indicators = pd.DataFrame(indicator_rows, columns=indicator_columns)
    validation = pd.DataFrame(validation_rows, columns=validation_columns)
    interim = pd.DataFrame(interim_rows, columns=interim_columns)
    period_tas = pd.DataFrame(period_tas_rows, columns=period_tas_columns)
    member_forced = pd.DataFrame(member_forced_rows, columns=member_forced_columns)
    grid_cells = pd.DataFrame(grid_rows, columns=grid_columns)

    if not grid_cells.empty:
        grid_cells = grid_cells.drop_duplicates(subset=["region", "grid_y", "grid_x", "lat", "lon"]).sort_values(
            ["region", "grid_y", "grid_x"]
        )

    model_forced, multimodel_forced = aggregate_forced_responses(member_forced)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    interim_output_path.parent.mkdir(parents=True, exist_ok=True)
    grid_cells_output_path.parent.mkdir(parents=True, exist_ok=True)
    period_tas_output_path.parent.mkdir(parents=True, exist_ok=True)
    model_forced_output_path.parent.mkdir(parents=True, exist_ok=True)
    multimodel_forced_output_path.parent.mkdir(parents=True, exist_ok=True)
    validation_output_path.parent.mkdir(parents=True, exist_ok=True)

    indicators.to_csv(output_path, index=False)
    interim.to_csv(interim_output_path, index=False)
    grid_cells.to_csv(grid_cells_output_path, index=False)
    period_tas.to_csv(period_tas_output_path, index=False)
    model_forced.to_csv(model_forced_output_path, index=False)
    multimodel_forced.to_csv(multimodel_forced_output_path, index=False)
    validation.to_csv(validation_output_path, index=False)

    ok_count = int((validation["status"] == "ok").sum()) if not validation.empty else 0
    logging.info("Wrote indicators with %d rows to %s", len(indicators), output_path)
    logging.info("Wrote annual regional JJA intermediate output with %d rows to %s", len(interim), interim_output_path)
    logging.info("Wrote grid-cell map for regions with %d rows to %s", len(grid_cells), grid_cells_output_path)
    logging.info("Wrote regional period tas table with %d rows to %s", len(period_tas), period_tas_output_path)
    logging.info("Wrote model forced response table with %d rows to %s", len(model_forced), model_forced_output_path)
    logging.info(
        "Wrote multi-model forced response table with %d rows to %s",
        len(multimodel_forced),
        multimodel_forced_output_path,
    )
    logging.info("Wrote validation summary with %d rows (%d ok) to %s", len(validation), ok_count, validation_output_path)


if __name__ == "__main__":
    main()
