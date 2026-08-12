"""Figure 02b: Annual regional JJA warming trajectories."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	MODEL_ORDER,
	REGION_COLORS,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot annual model-mean anomalies and equal-weighted multi-model means by region."""
	ensure_output_parent(output_path)

	data = inputs.annual_regional_anomalies.copy()
	data["year"] = pd.to_numeric(data["year"], errors="coerce").astype(int)
	data["jja_temperature_anomaly"] = pd.to_numeric(
		data["jja_temperature_anomaly"], errors="coerce"
	)

	model_annual = (
		data.groupby(["model", "region", "year"], as_index=False)["jja_temperature_anomaly"]
		.mean()
		.rename(columns={"jja_temperature_anomaly": "model_ensemble_mean_anomaly"})
	)

	multimodel_annual = (
		model_annual.groupby(["region", "year"], as_index=False)["model_ensemble_mean_anomaly"]
		.mean()
		.rename(columns={"model_ensemble_mean_anomaly": "multimodel_mean_anomaly"})
	)

	year_min = int(model_annual["year"].min())
	year_max = int(model_annual["year"].max())
	years = np.arange(year_min, year_max + 1)

	fig, axes = plt.subplots(1, len(REGION_ORDER), figsize=(16.2, 5.4), sharex=True, sharey=True)
	axes = np.atleast_1d(axes)

	legend_handles = []
	legend_labels = []

	for axis, region in zip(axes, REGION_ORDER):
		region_model = model_annual.loc[model_annual["region"].astype(str) == region].copy()

		for model in MODEL_ORDER:
			model_data = (
				region_model.loc[region_model["model"].astype(str) == model]
				.set_index("year")
				.reindex(years)
			)
			(line,) = axis.plot(
				years,
				model_data["model_ensemble_mean_anomaly"],
				color="#9ca3af",
				linewidth=1.2,
				alpha=0.8,
				zorder=1,
			)
			if region == REGION_ORDER[0] and model == MODEL_ORDER[0]:
				legend_handles.append(line)
				legend_labels.append("Model-specific forced response")

		region_mm = (
			multimodel_annual.loc[
				multimodel_annual["region"].astype(str) == region,
				["year", "multimodel_mean_anomaly"],
			]
			.set_index("year")
			.reindex(years)
		)
		(mm_line,) = axis.plot(
			years,
			region_mm["multimodel_mean_anomaly"],
			color=REGION_COLORS[region],
			linewidth=2.8,
			zorder=3,
		)
		if region == REGION_ORDER[0]:
			legend_handles.append(mm_line)
			legend_labels.append("Multi-model mean")

		axis.axhline(0.0, color="#374151", linewidth=0.9, linestyle="--", alpha=0.7)
		axis.set_title(f"{region} ({inputs.region_names[region]})")
		axis.set_xlabel("Year", fontsize=scaled_fontsize(9))
		axis.set_xlim(year_min, year_max)
		axis.set_xticks(np.arange(year_min, year_max + 1, 20))

	axes[0].set_ylabel(
		"Regional JJA warming (°C, vs 1995-2014)",
		fontsize=scaled_fontsize(9),
	)

	fig.suptitle(
		"Figure 2b. Annual Regional JJA Warming Time Series",
		fontsize=scaled_fontsize(14),
	)
	fig.legend(legend_handles, legend_labels, loc="lower center", ncol=2, frameon=True)
	fig.tight_layout(rect=(0, 0.08, 1, 0.94))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)

	return output_path
