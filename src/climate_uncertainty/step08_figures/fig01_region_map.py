"""Figure 01: Study region map (NEU/WCE/MED)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from matplotlib.colors import ListedColormap
import numpy as np
import pandas as pd
import regionmask
import xarray as xr

from climate_uncertainty.step08_figures.common import Step08Inputs
from climate_uncertainty.step08_figures.figure_style import (
	REGION_COLORS,
	REGION_ORDER,
	ensure_output_parent,
)


def _resolve_coord_name(dataset: xr.Dataset, candidates: tuple[str, ...], label: str) -> str:
	for name in candidates:
		if name in dataset.coords:
			return name
		if name in dataset.variables and name != "time":
			return name
	raise ValueError(f"Reference raw dataset missing {label} coordinate. Tried: {candidates}")


def _axis_edges(values: np.ndarray) -> np.ndarray:
	if values.ndim != 1 or values.size < 2:
		raise ValueError("Latitude/longitude coordinates must be one-dimensional with at least two points.")
	delta = np.diff(values)
	if np.any(delta <= 0.0):
		raise ValueError("Latitude/longitude coordinates must be strictly increasing.")
	edges = np.empty(values.size + 1, dtype=float)
	edges[1:-1] = values[:-1] + 0.5 * delta
	edges[0] = values[0] - 0.5 * delta[0]
	edges[-1] = values[-1] + 0.5 * delta[-1]
	return edges


def _find_project_root(output_path: Path) -> Path:
	manifest_rel = Path("metadata") / "data_manifest.csv"
	regions_rel = Path("metadata") / "regions.yml"

	search_roots: list[Path] = [output_path.resolve().parent]
	search_roots.extend(output_path.resolve().parents)
	cwd = Path.cwd().resolve()
	search_roots.append(cwd)
	search_roots.extend(cwd.parents)

	for root in search_roots:
		if (root / manifest_rel).exists() and (root / regions_rel).exists():
			return root

	raise FileNotFoundError(
		"Unable to locate project root for Figure 1. "
		"Expected metadata/data_manifest.csv and metadata/regions.yml in an ancestor path."
	)


def _load_reference_grid(project_root: Path) -> tuple[np.ndarray, np.ndarray]:
	manifest_path = project_root / "metadata" / "data_manifest.csv"
	if not manifest_path.exists():
		raise FileNotFoundError(f"Missing required file for Figure 1: {manifest_path}")

	manifest = pd.read_csv(manifest_path)
	if "path" not in manifest.columns or "variable" not in manifest.columns:
		raise ValueError("metadata/data_manifest.csv must contain 'path' and 'variable' columns.")

	tas_rows = manifest.loc[manifest["variable"].astype(str) == "tas"]
	if tas_rows.empty:
		raise ValueError("metadata/data_manifest.csv has no tas rows to read the reference grid.")

	reference_path = project_root / str(tas_rows.iloc[0]["path"])
	if not reference_path.exists():
		raise FileNotFoundError(
			"Reference raw file for Figure 1 was not found: "
			f"{reference_path}"
		)

	with xr.open_dataset(reference_path) as dataset:
		lat_name = _resolve_coord_name(dataset, ("lat", "latitude"), "latitude")
		lon_name = _resolve_coord_name(dataset, ("lon", "longitude"), "longitude")
		lat = np.asarray(dataset[lat_name].values, dtype=float)
		lon = np.asarray(dataset[lon_name].values, dtype=float)

	if lat.ndim != 1 or lon.ndim != 1:
		raise ValueError("Expected 1D latitude and longitude coordinates for Figure 1 reference grid.")

	lat_order = np.argsort(lat)
	lon_wrapped = ((lon + 180.0) % 360.0) - 180.0
	lon_order = np.argsort(lon_wrapped)

	lat_sorted = lat[lat_order]
	lon_sorted = lon_wrapped[lon_order]

	lat_step = float(np.median(np.diff(lat_sorted)))
	lon_step = float(np.median(np.diff(lon_sorted)))
	if not np.isclose(lat_step, 2.5, atol=0.05) or not np.isclose(lon_step, 2.5, atol=0.05):
		raise ValueError(
			"Figure 1 expected a 2.5x2.5 grid from g025 files. "
			f"Observed median spacing: dlat={lat_step:.3f}, dlon={lon_step:.3f}."
		)

	return lat_sorted, lon_sorted


def _build_region_masks(lat: np.ndarray, lon: np.ndarray, region_codes: list[str]) -> dict[str, np.ndarray]:
	ar6 = regionmask.defined_regions.ar6.land
	abbr_to_index = {abbr: idx for idx, abbr in enumerate(ar6.abbrevs)}

	missing_codes = [code for code in region_codes if code not in abbr_to_index]
	if missing_codes:
		raise ValueError(f"Unknown AR6 region code(s) for Figure 1: {missing_codes}")

	lat_da = xr.DataArray(lat, dims=("lat",), name="lat")
	lon_da = xr.DataArray(lon, dims=("lon",), name="lon")
	mask_3d = ar6.mask_3D(lon_da, lat_da)

	masks: dict[str, np.ndarray] = {}
	for code in region_codes:
		region_index = abbr_to_index[code]
		masks[code] = np.asarray(mask_3d.sel(region=region_index).values, dtype=bool)

	return masks


def _build_land_background_mask(lat: np.ndarray, lon: np.ndarray) -> np.ndarray:
	"""Return AR6 land coverage mask on the reference grid for map background."""
	ar6 = regionmask.defined_regions.ar6.land
	lat_da = xr.DataArray(lat, dims=("lat",), name="lat")
	lon_da = xr.DataArray(lon, dims=("lon",), name="lon")
	mask_3d = ar6.mask_3D(lon_da, lat_da)
	land_mask = np.asarray(mask_3d.any(dim="region").values, dtype=bool)
	if land_mask.shape != (lat.size, lon.size):
		raise ValueError(
			"Figure 1 background mask shape mismatch. "
			f"Expected {(lat.size, lon.size)}, got {land_mask.shape}."
		)
	return land_mask


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Draw AR6 region boundaries with all included 2.5x2.5 grid cells."""
	ensure_output_parent(output_path)
	project_root = _find_project_root(output_path)
	lat, lon = _load_reference_grid(project_root)

	region_codes = [code for code in REGION_ORDER if code in inputs.region_names]
	if not region_codes:
		raise ValueError("Figure 1 could not find region names for any configured AR6 region code.")

	region_masks = _build_region_masks(lat, lon, region_codes)
	land_mask = _build_land_background_mask(lat, lon)
	lat_edges = _axis_edges(lat)
	lon_edges = _axis_edges(lon)

	fig, ax = plt.subplots(figsize=(10.5, 7.4))
	ax.set_facecolor("#dbeafe")

	# Draw a map-style background on the same 2.5x2.5 grid to contextualize region cells.
	background = land_mask.astype(float)
	background_cmap = ListedColormap(["#dbeafe", "#f1f5f9"])
	ax.pcolormesh(
		lon_edges,
		lat_edges,
		background,
		cmap=background_cmap,
		vmin=0.0,
		vmax=1.0,
		shading="flat",
		linewidth=0.10,
		edgecolors="#cbd5e1",
		antialiased=False,
		zorder=0,
	)
	ax.contour(
		lon,
		lat,
		land_mask.astype(float),
		levels=[0.5],
		colors=["#94a3b8"],
		linewidths=0.9,
		zorder=1,
	)

	legend_handles: list[Patch] = []
	combined = np.zeros((lat.size, lon.size), dtype=bool)

	for code in region_codes:
		mask = region_masks[code]
		if mask.shape != (lat.size, lon.size):
			raise ValueError(
				f"Figure 1 mask shape mismatch for {code}: expected {(lat.size, lon.size)}, got {mask.shape}"
			)
		if not mask.any():
			raise ValueError(
				f"Figure 1 found zero included 2.5x2.5 grid cells for AR6 region {code}."
			)

		combined |= mask
		color = REGION_COLORS[code]
		for i_lat, j_lon in np.argwhere(mask):
			rect = Rectangle(
				(lon_edges[j_lon], lat_edges[i_lat]),
				lon_edges[j_lon + 1] - lon_edges[j_lon],
				lat_edges[i_lat + 1] - lat_edges[i_lat],
				facecolor=color,
				edgecolor="#475569",
				linewidth=0.28,
				alpha=0.50,
				zorder=2.5,
			)
			ax.add_patch(rect)

		ax.contour(lon, lat, mask.astype(float), levels=[0.5], colors=[color], linewidths=1.8, zorder=3)

		lon_center = float(np.mean(lon[mask.any(axis=0)]))
		lat_center = float(np.mean(lat[mask.any(axis=1)]))
		ax.text(
			lon_center,
			lat_center,
			code,
			fontsize=11,
			fontweight="bold",
			ha="center",
			va="center",
			color="#111827",
		)

		legend_handles.append(
			Patch(facecolor=color, edgecolor=color, alpha=0.42, label=f"{code} ({inputs.region_names[code]})")
		)

	if not combined.any():
		raise ValueError("Figure 1 has no selected AR6 region grid cells to plot.")

	i_sel, j_sel = np.where(combined)
	lon_min = float(lon_edges[j_sel.min()])
	lon_max = float(lon_edges[j_sel.max() + 1])
	lat_min = float(lat_edges[i_sel.min()])
	lat_max = float(lat_edges[i_sel.max() + 1])

	# Keep the selected Europe regions centered with visible surrounding context.
	lon_buffer = 10.0
	lat_buffer = 8.0
	ax.set_xlim(lon_min - lon_buffer, lon_max + lon_buffer)
	ax.set_ylim(lat_min - lat_buffer, lat_max + lat_buffer)
	ax.set_aspect("equal", adjustable="box")
	ax.set_xlabel("Longitude (°)")
	ax.set_ylabel("Latitude (°)")
	ax.grid(True, linestyle=":", linewidth=0.55, alpha=0.65, zorder=1)
	ax.set_title("Figure 1. Study Region Map (AR6 boundaries with included 2.5x2.5 grids)", pad=12)

	fig.legend(
		handles=legend_handles,
		title="AR6 region",
		loc="lower center",
		bbox_to_anchor=(0.5, 0.02),
		ncol=max(1, len(legend_handles)),
		frameon=True,
	)

	fig.tight_layout(rect=(0.0, 0.10, 1.0, 1.0))
	fig.savefig(output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path
