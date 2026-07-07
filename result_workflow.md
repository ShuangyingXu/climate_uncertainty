---

## 15. Required Figures

### Figure 1: Map of Study Regions

Show the selected regions of Northern Europe, Central Europe, the Mediterranean, and Europe as a broader reference region.

Purpose:

> Define the spatial scope of the regional comparison.

### Figure 2: Projected Summer Warming by Model

Show $Y_{m,r,R,P}$ for each model, region, and period using boxplots, violin plots, or model-wise dots.

Purpose:

> Show both within-model spread and between-model differences in ensemble mean warming.

### Figure 3: Internal Uncertainty vs Model Uncertainty

For each region and period, show:

$$
\sigma_{\mathrm{internal},R,P}
=
\sqrt{U_{\mathrm{internal},R,P}}
$$

and

$$
\sigma_{\mathrm{model},R,P}
=
\sqrt{U_{\mathrm{model},R,P}}.
$$

Purpose:

> Compare the absolute magnitude of the two uncertainty sources.

### Figure 4: Uncertainty Contribution Stacked Bars

For each region-period combination, show:

$$
C_{\mathrm{internal},R,P}
$$

and

$$
C_{\mathrm{model},R,P}.
$$

Purpose:

> This is the central figure of the seminar project because it shows the decomposition of total uncertainty.

### Figure 5: Signal-to-Noise Ratio by Region and Period

For each region-period combination, show:

$$
\mathrm{SNR}_{\mathrm{internal},R,P}
=
\frac{|\overline{Y}_{\cdot,R,P}|}
{\sqrt{U_{\mathrm{internal},R,P}}}.
$$

Add horizontal reference lines at:

$$
\mathrm{SNR}=1
$$

and optionally:

$$
\mathrm{SNR}=2.
$$

Purpose:

> Evaluate whether the projected warming signal is larger than internal climate variability.

### Figure 6: Signal vs Internal Noise Scatter Plot

For each region-period combination, plot:

$$
x = \sigma_{\mathrm{internal},R,P}
$$

and

$$
y = |S_{R,P}|.
$$

Each point should represent one region-period combination. Points can be labelled by region and styled by future period.

Purpose:

> Show whether high SNR is caused by a strong warming signal, weak internal variability, or both.

### Figure 7: Time Evolution of Uncertainty and SNR

Show how uncertainty and SNR change across:

$$
P_1,
\quad
P_2,
\quad
P_3.
$$

Possible vertical-axis choices are:

$$
U_{\mathrm{internal},R,P},
\qquad
U_{\mathrm{model},R,P},
$$

or:

$$
C_{\mathrm{internal},R,P},
\qquad
C_{\mathrm{model},R,P},
$$

or:

$$
\mathrm{SNR}_{\mathrm{internal},R,P}.
$$

Purpose:

> Evaluate whether the dominant source of uncertainty and the detectability of the warming signal change with projection horizon.

### Figure 8: Full-Member vs Balanced 20-Member Sensitivity

Compare:

$$
C_{\mathrm{model}}^{\mathrm{full}}
$$

with:

$$
C_{\mathrm{model}}^{20}.
$$

Also compare:

$$
\mathrm{SNR}_{\mathrm{internal}}^{\mathrm{full}}
$$

with:

$$
\mathrm{SNR}_{\mathrm{internal}}^{20}.
$$

This can be shown with scatter plots or paired bar charts.

Purpose:

> Check whether the main uncertainty-decomposition and SNR conclusions depend on unequal ensemble sizes.

---

## 18. Tables

### Table 1: Selected Models and Ensemble Sizes

Include model name, forcing pathway, number of members, period coverage, and variable.

### Table 2: Region Definitions

Include region name, latitude range, longitude range, and number of grid cells.

### Table 3: Main Uncertainty Estimates

For each region and period, report:

$$
U_{\mathrm{internal},R,P},
\quad
U_{\mathrm{model},R,P},
\quad
U_{\mathrm{total},R,P},
\quad
C_{\mathrm{internal},R,P},
\quad
C_{\mathrm{model},R,P}.
$$

### Table 4: Signal-to-Noise Ratio Diagnostics

For each region and period, report:

$$
S_{R,P},
\quad
\sigma_{\mathrm{internal},R,P},
\quad
\sigma_{\mathrm{total},R,P},
\quad
\mathrm{SNR}_{\mathrm{internal},R,P},
\quad
\mathrm{SNR}_{\mathrm{total},R,P}.
$$

The main text should emphasize $\mathrm{SNR}_{\mathrm{internal},R,P}$. $\mathrm{SNR}_{\mathrm{total},R,P}$ should be interpreted as a supplementary fixed-scenario robustness diagnostic.

### Table 5: Bootstrap Confidence Intervals

For each region and period, report confidence intervals for:

$$
C_{\mathrm{internal},R,P},
\quad
C_{\mathrm{model},R,P},
\quad
\mathrm{SNR}_{\mathrm{internal},R,P},
$$

and optionally:

$$
\mathrm{SNR}_{\mathrm{total},R,P}.
$$

### Table 6: Sensitivity Analysis Results

Compare the full-member design and the balanced 20-member design for:

$$
C_{\mathrm{internal}},
\quad
C_{\mathrm{model}},
\quad
\mathrm{SNR}_{\mathrm{internal}}.
$$

---

## 19. Expected Interpretation of Results

The final seminar paper should avoid claiming specific numerical conclusions before the analysis is completed. However, the interpretation can be structured around the following expected discussion points.

### 19.1 Suitability of MMLEAv2

MMLEAv2 is suitable because it provides a multi-model large ensemble structure. This allows the project to estimate both:

$$
U_{\mathrm{internal}}
$$

and:

$$
U_{\mathrm{model}}.
$$

### 19.2 Regional Dependence of Uncertainty Sources

The relative importance of internal variability and model uncertainty may differ across regions:

$$
C_{\mathrm{internal},R,P}
\neq
C_{\mathrm{internal},R',P}.
$$

Similarly:

$$
C_{\mathrm{model},R,P}
\neq
C_{\mathrm{model},R',P}.
$$

This means that different regions may have different uncertainty structures.

### 19.3 Time Dependence of Uncertainty Sources

The dominant source of uncertainty may change across future periods:

$$
C_{\mathrm{internal},R,P_1},
\quad
C_{\mathrm{internal},R,P_2},
\quad
C_{\mathrm{internal},R,P_3}
$$

may show a different pattern from:

$$
C_{\mathrm{model},R,P_1},
\quad
C_{\mathrm{model},R,P_2},
\quad
C_{\mathrm{model},R,P_3}.
$$

A possible hypothesis is that internal variability may be relatively more important in the near term, while model uncertainty may become more important in the late century. This should be tested empirically.


### 19.4 Interpretation of Signal-to-Noise Ratio

SNR should be used to interpret the strength of the warming signal relative to internal variability. A high model-uncertainty contribution does not necessarily mean the warming signal is weak. It can also mean that all models warm strongly, but they disagree about the magnitude of warming.

A useful interpretation is:

$$
C_{\mathrm{model},R,P} \text{ high}
\quad \text{and} \quad
\mathrm{SNR}_{\mathrm{internal},R,P} \text{ high}
$$

means:

> The warming signal is robust relative to internal variability, but the magnitude of warming differs across climate models.

By contrast:

$$
C_{\mathrm{model},R,P} \text{ high}
\quad \text{and} \quad
\mathrm{SNR}_{\mathrm{internal},R,P} \approx 1
$$

would mean:

> Model differences are large, and the warming signal is only comparable to internal variability.

For regional multi-decadal summer mean temperature, the expected result is that $\mathrm{SNR}_{\mathrm{internal}}$ will increase from mid-century to late-century because the forced warming signal grows with projection horizon.

---

## 20. Complete Workflow Summary

The full workflow is:

1. Select MMLEAv2 monthly $tas$ data.
2. Select five SSP370 large ensemble models.
3. Use all available ensemble members from each selected model.
4. Define study regions and future periods.
5. Select JJA months.
6. Compute area-weighted regional JJA mean temperature.
7. Compute period means.
8. Compute anomalies relative to the 1981--2010 baseline.
9. Define the core response variable:

$$
Y_{m,r,R,P}=\Delta I_{m,r,P,R}.
$$

10. Estimate model-specific forced responses:

$$
\overline{Y}_{m,R,P}
=
\frac{1}{n_m}\sum_{r=1}^{n_m}Y_{m,r,R,P}.
$$

11. Estimate internal uncertainty:

$$
U_{\mathrm{internal},R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}
 s^2_{\mathrm{internal},m,R,P}.
$$

12. Estimate model uncertainty:

$$
U_{\mathrm{model},R,P}
=
\frac{1}{M-1}
\sum_{m=1}^{M}
\left(
\overline{Y}_{m,R,P}
-
\overline{Y}_{\cdot,R,P}
\right)^2.
$$

13. Compute total uncertainty:

$$
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
$$

14. Compute contribution ratios:

$$
C_{\mathrm{internal},R,P}
=
\frac{U_{\mathrm{internal},R,P}}{U_{\mathrm{total},R,P}},
\qquad
C_{\mathrm{model},R,P}
=
\frac{U_{\mathrm{model},R,P}}{U_{\mathrm{total},R,P}}.
$$

15. Compute signal-to-noise ratio diagnostics:

$$
\mathrm{SNR}_{\mathrm{internal},R,P}
=
\frac{|\overline{Y}_{\cdot,R,P}|}
{\sqrt{U_{\mathrm{internal},R,P}}}.
$$

16. Compare regions and periods using both uncertainty contributions and SNR.

### 20.1 Required Intermediate Result Files For Each Script Step

To make every pipeline step inspectable and reproducible, each script should write at least one intermediate artifact.

| Step | Script | Main output | Intermediate output(s) for step checking |
|---|---|---|---|
| 1 | scripts/01_make_manifest.py | metadata/data_manifest.csv | metadata/unmatched_files.csv |
| 2 | scripts/02_compute_indicators.py | data/processed/indicators.csv; data/processed/model_forced_response.csv; data/processed/multimodel_forced_response.csv | data/interim/regional_jja_annual.csv; data/interim/region_grid_cells.csv; data/interim/regional_period_tas.csv; tables/indicator_validation.csv |
| 3 | scripts/03_compute_uncertainty.py | tables/uncertainty_components.csv; tables/snr_metrics.csv | data/interim/model_period_stats.csv; tables/uncertainty_validation.csv; tables/snr_validation.csv |
| 4 | scripts/04_bootstrap.py | tables/bootstrap_ci.csv | data/interim/bootstrap_replicates.csv; tables/balanced20_sensitivity.csv; tables/bootstrap_validation.csv; tables/snr_bootstrap_validation.csv |
| 5 | scripts/05_plot_figures.py | figures/*.png | tables/figure_index.csv |
| 6 | scripts/06_render_report.py | report/report.pdf; report/report.docx | tables/report_render_log.csv |

This stepwise output design ensures that if a downstream step fails, you can inspect upstream intermediate files directly and diagnose the exact issue without rerunning the full workflow.

---

## 21. Final Design

| Item | choice |
|---|---|
| Dataset | MMLEAv2 |
| Main variable | $tas$ |
| Indicator | Regional JJA mean temperature change |
| Baseline | 1981--2010 |
| Future periods | 2011–2040, 2041--2070 and 2071--2099 |
| Main models | ACCESS-ESM1-5, CanESM5, CESM2, E3SMv2, MPI-ESM1-2-LR |
| Ensemble members | All available members CMIP6|
| Pathway | SSP370 |
| Uncertainty sources | Internal variability and model uncertainty |


A concise description of the final seminar project is:

> This project uses all available members from five CMIP6/SSP370 large ensemble models in MMLEAv2 to estimate regional JJA mean temperature change relative to 1981--2010. It decomposes projection uncertainty into internal variability and model uncertainty using a hierarchical variance decomposition, computes signal-to-noise ratio diagnostics to assess whether the warming signal is large relative to internal variability, compares the resulting uncertainty and SNR structure across regions and future periods.
