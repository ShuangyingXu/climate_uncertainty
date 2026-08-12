"""Figure 15: Comparison of total SNR and threshold exceedance probability."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
    PERIOD_COLORS,
    PERIOD_LABELS,
    PERIOD_ORDER,
    REGION_ORDER,
    ensure_output_parent,
    scaled_fontsize,
    sort_region_period,
)


def generate_15a(inputs: Step08Inputs, output_path: Path) -> Path:
    """Figure 15a: relationship between total SNR and exceedance probabilities."""
    ensure_output_parent(output_path)
    data = sort_region_period(inputs.regional_temporal_summary)

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(13.6, 5.8),
        sharex=True,
        sharey=True,
    )

    metric_map = {
        "probability_exceeding_2c": "P(ΔT > 2°C)",
        "probability_exceeding_3c": "P(ΔT > 3°C)",
    }

    marker_map = {
        "NEU": "o",
        "WCE": "s",
        "MED": "^",
    }

    for axis, (column, title) in zip(axes, metric_map.items()):
        for region in REGION_ORDER:
            subset = (
                data.loc[data["region"].astype(str) == region]
                .set_index("period_id")
                .reindex(PERIOD_ORDER)
                .reset_index()
            )

            for _, row in subset.iterrows():
                period = str(row["period_id"])

                axis.scatter(
                    row["total_snr"],
                    100.0 * row[column],
                    color=PERIOD_COLORS[period],
                    marker=marker_map[region],
                    s=85,
                    edgecolor="#111827",
                    linewidth=0.5,
                )

        axis.set_title(title)
        axis.set_xlabel("Total SNR (unitless)", fontsize=scaled_fontsize(9))
        axis.grid(
            True,
            linestyle=":",
            alpha=0.5,
        )

    axes[0].set_ylabel(
        "Threshold exceedance probability (%)",
        fontsize=scaled_fontsize(9),
    )

    period_legend_handles = []

    for period in PERIOD_ORDER:
        handle = plt.Line2D(
            [0],
            [0],
            marker="o",
            linestyle="None",
            markerfacecolor=PERIOD_COLORS[period],
            markeredgecolor="#111827",
            markersize=8,
        )
        period_legend_handles.append(handle)

    region_legend_handles = []

    for region in REGION_ORDER:
        handle = plt.Line2D(
            [0],
            [0],
            marker=marker_map[region],
            linestyle="None",
            markerfacecolor="#ffffff",
            markeredgecolor="#111827",
            markersize=8,
        )
        region_legend_handles.append(handle)

    period_y = 0.140
    title_x = 0.25
    legend_x = 0.300

    fig.text(
        title_x,
        period_y,
        "Period:",
        ha="left",
        va="center",
        fontweight="bold",
    )

    fig.legend(
        handles=period_legend_handles,
        labels=[PERIOD_LABELS[period] for period in PERIOD_ORDER],
        loc="center left",
        bbox_to_anchor=(legend_x, period_y),
        bbox_transform=fig.transFigure,
        ncol=len(PERIOD_ORDER),
        frameon=False,
        handletextpad=0.5,
        columnspacing=1.5,
        borderaxespad=0.0,
    )

    region_y = 0.100

    fig.text(
        title_x,
        region_y,
        "Region:",
        ha="left",
        va="center",
        fontweight="bold",
    )

    fig.legend(
        handles=region_legend_handles,
        labels=[
            f"{region} ({inputs.region_names[region]})"
            for region in REGION_ORDER
        ],
        loc="center left",
        bbox_to_anchor=(legend_x, region_y),
        bbox_transform=fig.transFigure,
        ncol=len(REGION_ORDER),
        frameon=False,
        handletextpad=0.5,
        columnspacing=1.5,
        borderaxespad=0.0,
    )

    fig.suptitle(
        "Figure 15. Total SNR and Threshold Probability Comparison",
        fontsize=scaled_fontsize(14),
    )

    fig.tight_layout(rect=(0, 0.18, 1, 0.94))

    save_figure_without_titles(fig, 
        output_path,
        bbox_inches="tight",
    )

    plt.close(fig)

    return output_path


def generate_15b(inputs: Step08Inputs, output_path: Path) -> Path:
    """Figure 15b: mid-century warming distributions relative to 2C and 3C thresholds."""
    ensure_output_parent(output_path)
    data = inputs.period_mean_regional_warming.copy()
    data = data.loc[data["period_id"].astype(str) == "P2"].copy()

    fig, axes = plt.subplots(1, len(REGION_ORDER), figsize=(15.4, 5.8), sharey=True)
    axes = np.atleast_1d(axes)

    for axis, region in zip(axes, REGION_ORDER):
        subset = data.loc[data["region"].astype(str) == region, "period_mean_jja_warming"]
        axis.hist(
            subset,
            bins=18,
            color=PERIOD_COLORS["P2"],
            alpha=0.75,
            edgecolor="#0f172a",
            linewidth=0.5,
        )
        axis.axvline(2.0, color="#b91c1c", linestyle="--", linewidth=1.6, label="2°C threshold")
        axis.axvline(3.0, color="#7f1d1d", linestyle=":", linewidth=1.8, label="3°C threshold")
        axis.set_title(f"{region} ({inputs.region_names[region]})")
        axis.set_xlabel("Regional JJA warming (°C)")
        axis.grid(True, linestyle=":", alpha=0.45)

    axes[0].set_ylabel("Member count")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, frameon=True)
    fig.suptitle(
        "Figure 15b. Mid-Century Regional Warming Distributions Relative to 2°C and 3°C Thresholds",
        fontsize=scaled_fontsize(14),
    )
    fig.tight_layout(rect=(0, 0.10, 1, 0.94))
    save_figure_without_titles(fig, output_path, bbox_inches="tight")
    plt.close(fig)

    return output_path


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
    """Backward-compatible alias for Figure 15a generation."""
    return generate_15a(inputs, output_path)
