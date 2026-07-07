from __future__ import annotations

import argparse
import logging
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create seminar figures from uncertainty outputs")
    parser.add_argument("--uncertainty", default="tables/uncertainty_components.csv")
    parser.add_argument("--snr", default="tables/snr_metrics.csv")
    parser.add_argument("--bootstrap-ci", default="tables/bootstrap_ci.csv")
    parser.add_argument("--output-dir", default="figures")
    parser.add_argument("--figure-index", default="tables/figure_index.csv")
    return parser.parse_args()


def save_figure(fig: plt.Figure, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def make_placeholder(output_path: Path, text: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.text(0.5, 0.5, text, ha="center", va="center")
    ax.set_axis_off()
    save_figure(fig, output_path)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    uncertainty_path = Path(args.uncertainty)
    snr_path = Path(args.snr)
    bootstrap_ci_path = Path(args.bootstrap_ci)
    output_dir = Path(args.output_dir)
    figure_index_path = Path(args.figure_index)
    output_dir.mkdir(parents=True, exist_ok=True)

    if not uncertainty_path.exists():
        raise FileNotFoundError(f"Uncertainty table not found: {uncertainty_path}")

    df = pd.read_csv(uncertainty_path)
    figure_rows: list[dict[str, object]] = []

    if df.empty:
        logging.warning("Uncertainty table is empty. Creating placeholder figure.")
        placeholder_path = output_dir / "placeholder_no_data.png"
        make_placeholder(placeholder_path, "No data available yet\nRun scripts 01-04 first")
        figure_rows.append(
            {
                "figure_id": "placeholder_no_data",
                "path": str(placeholder_path.as_posix()),
                "status": "placeholder",
                "source": str(uncertainty_path.as_posix()),
                "notes": "Created because uncertainty table was empty",
            }
        )
    else:
        plot_df = df.copy()
        plot_df["region_period"] = plot_df["region"].astype(str) + " | " + plot_df["period"].astype(str)

        fig1, ax1 = plt.subplots(figsize=(10, 5.5))
        x = np.arange(len(plot_df))
        ax1.bar(x, plot_df["C_internal"], label="C_internal")
        ax1.bar(x, plot_df["C_model"], bottom=plot_df["C_internal"], label="C_model")
        ax1.set_xticks(x)
        ax1.set_xticklabels(plot_df["region_period"], rotation=45, ha="right")
        ax1.set_ylim(0.0, 1.0)
        ax1.set_ylabel("Contribution ratio")
        ax1.set_title("Internal vs model uncertainty contributions")
        ax1.legend()
        contrib_path = output_dir / "uncertainty_contributions.png"
        save_figure(fig1, contrib_path)
        figure_rows.append(
            {
                "figure_id": "uncertainty_contributions",
                "path": str(contrib_path.as_posix()),
                "status": "ok",
                "source": str(uncertainty_path.as_posix()),
                "notes": "Stacked contribution plot by region-period",
            }
        )

        fig2, ax2 = plt.subplots(figsize=(10, 5.5))
        ax2.bar(x - 0.2, plot_df["U_internal"], width=0.4, label="U_internal")
        ax2.bar(x + 0.2, plot_df["U_model"], width=0.4, label="U_model")
        ax2.set_xticks(x)
        ax2.set_xticklabels(plot_df["region_period"], rotation=45, ha="right")
        ax2.set_ylabel("Variance")
        ax2.set_title("Variance decomposition by region-period")
        ax2.legend()
        variance_path = output_dir / "uncertainty_variance_components.png"
        save_figure(fig2, variance_path)
        figure_rows.append(
            {
                "figure_id": "uncertainty_variance_components",
                "path": str(variance_path.as_posix()),
                "status": "ok",
                "source": str(uncertainty_path.as_posix()),
                "notes": "Bar plot of U_internal and U_model",
            }
        )

    if snr_path.exists():
        snr_df = pd.read_csv(snr_path)
        if snr_df.empty:
            snr_placeholder = output_dir / "snr_placeholder.png"
            make_placeholder(snr_placeholder, "No SNR metrics available")
            figure_rows.append(
                {
                    "figure_id": "snr_internal_total",
                    "path": str(snr_placeholder.as_posix()),
                    "status": "placeholder",
                    "source": str(snr_path.as_posix()),
                    "notes": "SNR table exists but is empty",
                }
            )
        else:
            plot_snr = snr_df.copy()
            plot_snr["region_period"] = plot_snr["region"].astype(str) + " | " + plot_snr["period"].astype(str)
            plot_snr = plot_snr.sort_values(["region", "period"]).reset_index(drop=True)

            x = np.arange(len(plot_snr))
            fig_snr, ax_snr = plt.subplots(figsize=(10, 5.5))
            ax_snr.bar(x - 0.2, plot_snr["snr_internal"], width=0.4, label="SNR internal")
            ax_snr.bar(x + 0.2, plot_snr["snr_total"], width=0.4, label="SNR total")
            ax_snr.axhline(1.0, color="gray", linestyle="--", linewidth=1.0)
            ax_snr.axhline(2.0, color="gray", linestyle=":", linewidth=1.0)
            ax_snr.set_xticks(x)
            ax_snr.set_xticklabels(plot_snr["region_period"], rotation=45, ha="right")
            ax_snr.set_ylabel("Signal-to-noise ratio")
            ax_snr.set_title("Regional warming SNR (internal vs total uncertainty)")
            ax_snr.legend()

            snr_plot_path = output_dir / "snr_internal_total.png"
            save_figure(fig_snr, snr_plot_path)
            figure_rows.append(
                {
                    "figure_id": "snr_internal_total",
                    "path": str(snr_plot_path.as_posix()),
                    "status": "ok",
                    "source": str(snr_path.as_posix()),
                    "notes": "Grouped bars for snr_internal and snr_total with reference lines at 1 and 2",
                }
            )
    else:
        figure_rows.append(
            {
                "figure_id": "snr_internal_total",
                "path": "",
                "status": "missing_input",
                "source": str(snr_path.as_posix()),
                "notes": "SNR metrics input table was not found",
            }
        )

    if bootstrap_ci_path.exists():
        ci_df = pd.read_csv(bootstrap_ci_path)
        ci_c_model = ci_df[ci_df["metric"] == "C_model"].copy() if not ci_df.empty else pd.DataFrame()
        if ci_c_model.empty:
            ci_placeholder = output_dir / "bootstrap_ci_placeholder.png"
            make_placeholder(ci_placeholder, "No bootstrap CI data for C_model")
            figure_rows.append(
                {
                    "figure_id": "bootstrap_ci_placeholder",
                    "path": str(ci_placeholder.as_posix()),
                    "status": "placeholder",
                    "source": str(bootstrap_ci_path.as_posix()),
                    "notes": "Missing C_model rows in bootstrap CI table",
                }
            )
        else:
            ci_c_model["region_period"] = ci_c_model["region"].astype(str) + " | " + ci_c_model["period"].astype(str)
            ci_c_model = ci_c_model.sort_values("region_period").reset_index(drop=True)
            x = np.arange(len(ci_c_model))
            y = ci_c_model["p50"].to_numpy()
            y_low = y - ci_c_model["p2_5"].to_numpy()
            y_high = ci_c_model["p97_5"].to_numpy() - y

            fig3, ax3 = plt.subplots(figsize=(10, 5.5))
            ax3.errorbar(x, y, yerr=[y_low, y_high], fmt="o", capsize=4)
            ax3.set_xticks(x)
            ax3.set_xticklabels(ci_c_model["region_period"], rotation=45, ha="right")
            ax3.set_ylim(0.0, 1.0)
            ax3.set_ylabel("C_model")
            ax3.set_title("Bootstrap median and 95% CI for C_model")
            ci_path = output_dir / "bootstrap_ci_c_model.png"
            save_figure(fig3, ci_path)
            figure_rows.append(
                {
                    "figure_id": "bootstrap_ci_c_model",
                    "path": str(ci_path.as_posix()),
                    "status": "ok",
                    "source": str(bootstrap_ci_path.as_posix()),
                    "notes": "Median and percentile intervals for C_model",
                }
            )
    else:
        figure_rows.append(
            {
                "figure_id": "bootstrap_ci_c_model",
                "path": "",
                "status": "missing_input",
                "source": str(bootstrap_ci_path.as_posix()),
                "notes": "Bootstrap CI input table was not found",
            }
        )

    figure_index_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(figure_rows, columns=["figure_id", "path", "status", "source", "notes"]).to_csv(figure_index_path, index=False)
    logging.info("Saved figures to %s", output_dir)
    logging.info("Wrote figure index to %s", figure_index_path)


if __name__ == "__main__":
    main()
