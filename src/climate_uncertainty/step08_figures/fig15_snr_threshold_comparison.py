"""Figure 15: Comparison of total SNR and threshold exceedance probability."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from climate_uncertainty.step08_figures.common import Step08Inputs
from climate_uncertainty.step08_figures.figure_style import (
    PERIOD_COLORS,
    PERIOD_LABELS,
    PERIOD_ORDER,
    REGION_ORDER,
    ensure_output_parent,
    sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
    """Plot relationship between total SNR and exceedance probabilities."""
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
        axis.set_xlabel("Total SNR (unitless)")
        axis.grid(
            True,
            linestyle=":",
            alpha=0.5,
        )

    axes[0].set_ylabel("Threshold exceedance probability (%)")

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
        fontsize=14,
    )

    fig.tight_layout(rect=(0, 0.18, 1, 0.94))

    fig.savefig(
        output_path,
        bbox_inches="tight",
    )

    plt.close(fig)

    return output_path