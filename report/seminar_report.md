# Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2

## Abstract

Using MMLEAv2 tas projections under SSP370, this report quantifies regional JJA warming uncertainty for NEU, WCE, and MED across 2021-2040, 2041-2060, and 2081-2100 relative to 1995-2014. The largest mean warming in the generated outputs is 5.444 C in WCE (2081-2100), while the smallest is 0.983 C in NEU (2021-2040). Internal variability and model uncertainty are decomposed hierarchically, then interpreted with equal-model-weighted mixture prediction ranges, total/internal SNR diagnostics, and threshold exceedance probabilities. Robustness from hierarchical bootstrap and balanced 20-member sensitivity indicates stable Step 05-07 conclusions with mean absolute deltas of 0.002 in total SD and 0.010 in total SNR.

## 1. Introduction

Regional summer warming over Europe can be large even in periods where uncertainty remains substantial. This workflow isolates fixed-scenario uncertainty into internal variability and model uncertainty using equal model weighting across five MMLEAv2 large-ensemble models.

Research questions:

1. How large is regional JJA warming relative to the 1995-2014 baseline?
2. How do internal variability, model uncertainty, and their contribution rates vary by region and period?
3. How clear is the warming signal relative to uncertainty, and what does that imply for threshold exceedance probabilities?

## 2. Data and Study Regions

Dataset and setup follow workflow constraints: MMLEAv2, variable tas, SSP370, regions NEU/WCE/MED, baseline 1995-2014, and periods P1/P2/P3.

Model member counts used by this run:

| model | Members used |
| --- | --- |
| ACCESS-ESM1-5 | 40 |
| CESM2(CMIP6) | 50 |
| CanESM5 | 25 |
| E3SMv2 | 21 |
| MPI-ESM1-2-LR | 30 |

The analysis uses equal model-level weighting to avoid over-weighting models with larger ensemble sizes.

## 3. Methods

Step 09 reuses generated CSV outputs from Steps 05-08 and does not recompute climate diagnostics. The report compiles decomposition, diagnostics, and robustness metrics directly from those outputs.

### 3.1 Formula Summary

The main formulas follow workflow Section 17:


$$
F_{R,P}(y)=\frac{1}{M}\sum_{m=1}^{M}
\frac{1}{n_m}\sum_{r=1}^{n_m}\mathbf{1}(Y_{m,r,R,P}\le y),
\qquad
Q_{q,R,P}=F^{-1}_{R,P}(q)
$$

$$
\mathrm{PI}_{90,R,P}=[Q_{0.05,R,P},Q_{0.95,R,P}],
\qquad
W_{90,R,P}=Q_{0.95,R,P}-Q_{0.05,R,P}
$$
$$
T^{\mathrm{JJA}}_{m,r,y,g}=
\frac{30T_{m,r,y,6,g}+31T_{m,r,y,7,g}+31T_{m,r,y,8,g}}{92}
$$

$$
I_{m,r,y,R}=\sum_{g\in R} w_g T^{\mathrm{JJA}}_{m,r,y,g},
\qquad
w_g=\frac{\cos(\phi_g)}{\sum_{h\in R}\cos(\phi_h)}
$$

$$
I_{m,r,P_0,R}=\frac{1}{|P_0|}\sum_{y\in P_0} I_{m,r,y,R},
\qquad
\Delta I_{m,r,y,R}=I_{m,r,y,R}-I_{m,r,P_0,R}
$$

$$
Y_{m,r,R,P}=\frac{1}{|P|}\sum_{y\in P}\Delta I_{m,r,y,R}
$$

$$
U_{\mathrm{internal},R,P}=\frac{1}{M}\sum_{m=1}^{M}
\left[
\frac{1}{n_m-1}\sum_{r=1}^{n_m}(Y_{m,r,R,P}-\overline{Y}_{m,R,P})^2
\right]
$$

$$
U_{\mathrm{model},R,P}=
\frac{1}{M-1}\sum_{m=1}^{M}(\overline{Y}_{m,R,P}-\overline{Y}_{\cdot,R,P})^2,
\qquad
U_{\mathrm{total},R,P}=U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}
$$

$$
\mathrm{SNR}^{\mathrm{total}}_{R,P}=
\frac{|\overline{Y}_{\cdot,R,P}|}{\sqrt{U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}}},
\qquad
\mathrm{SNR}^{\mathrm{internal}}_{R,P}=
\frac{|\overline{Y}_{\cdot,R,P}|}{\sqrt{U_{\mathrm{internal},R,P}}}
$$

$$
p_{R,P}(\theta)=\frac{1}{M}\sum_{m=1}^{M}
\left(
\frac{1}{n_m}\sum_{r=1}^{n_m}\mathbf{1}(Y_{m,r,R,P}>\theta)
\right)
$$

## 4. Results

### 5.1 Key Findings from Generated Tables

1. Maximum warming appears in WCE (2081-2100) at 5.444 C.
2. Minimum warming appears in NEU (2021-2040) at 0.983 C.
3. In near-term P1, the largest internal contribution is WCE at 33.112%.
4. In long-term P3, the largest model contribution is NEU at 96.802%.
5. Highest total SNR is MED (2081-2100) at 4.694; lowest total SNR is NEU (2021-2040) at 1.543.
6. Highest P(DeltaT > 3C) is MED (2081-2100) at 1.000; lowest is MED (2021-2040) at 0.000.

### 5.2 Regional-Temporal Master Summary

| region | period | Mean warming (C) | Total SD (C) | Internal contribution | Model contribution | Total SNR | P(DeltaT > 2C) | P(DeltaT > 3C) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MED | 2021-2040 | 1.289 | 0.422 | 0.158 | 0.842 | 3.054 | 0.008 | 0.000 |
| MED | 2041-2060 | 2.409 | 0.602 | 0.105 | 0.895 | 4.000 | 0.691 | 0.216 |
| MED | 2081-2100 | 4.943 | 1.053 | 0.034 | 0.966 | 4.694 | 1.000 | 1.000 |
| NEU | 2021-2040 | 0.983 | 0.637 | 0.202 | 0.798 | 1.543 | 0.029 | 0.000 |
| NEU | 2041-2060 | 1.959 | 0.913 | 0.123 | 0.877 | 2.145 | 0.432 | 0.138 |
| NEU | 2081-2100 | 4.022 | 1.727 | 0.032 | 0.968 | 2.329 | 0.948 | 0.606 |
| WCE | 2021-2040 | 1.379 | 0.519 | 0.331 | 0.669 | 2.656 | 0.084 | 0.000 |
| WCE | 2041-2060 | 2.606 | 0.688 | 0.197 | 0.803 | 3.785 | 0.770 | 0.341 |
| WCE | 2081-2100 | 5.444 | 1.169 | 0.082 | 0.918 | 4.657 | 1.000 | 1.000 |

### 5.3 Model-Specific Forced Responses

Model-specific forced responses are shown together with the equal-model-weighted multi-model mean for each region and future period.

| model | region | period | Model forced response (C) | Multi-model mean (C) |
| --- | --- | --- | --- | --- |
| ACCESS-ESM1-5 | MED | 2021-2040 | 1.401 | 1.289 |
| CanESM5 | MED | 2021-2040 | 1.723 | 1.289 |
| CESM2(CMIP6) | MED | 2021-2040 | 0.955 | 1.289 |
| E3SMv2 | MED | 2021-2040 | 1.548 | 1.289 |
| MPI-ESM1-2-LR | MED | 2021-2040 | 0.819 | 1.289 |
| ACCESS-ESM1-5 | MED | 2041-2060 | 2.457 | 2.409 |
| CanESM5 | MED | 2041-2060 | 3.113 | 2.409 |
| CESM2(CMIP6) | MED | 2041-2060 | 1.940 | 2.409 |
| E3SMv2 | MED | 2041-2060 | 2.788 | 2.409 |
| MPI-ESM1-2-LR | MED | 2041-2060 | 1.748 | 2.409 |
| ACCESS-ESM1-5 | MED | 2081-2100 | 4.690 | 4.943 |
| CanESM5 | MED | 2081-2100 | 6.217 | 4.943 |
| CESM2(CMIP6) | MED | 2081-2100 | 4.195 | 4.943 |
| E3SMv2 | MED | 2081-2100 | 5.806 | 4.943 |
| MPI-ESM1-2-LR | MED | 2081-2100 | 3.806 | 4.943 |
| ACCESS-ESM1-5 | NEU | 2021-2040 | 0.649 | 0.983 |
| CanESM5 | NEU | 2021-2040 | 1.535 | 0.983 |
| CESM2(CMIP6) | NEU | 2021-2040 | 0.372 | 0.983 |
| E3SMv2 | NEU | 2021-2040 | 1.643 | 0.983 |
| MPI-ESM1-2-LR | NEU | 2021-2040 | 0.717 | 0.983 |
| ACCESS-ESM1-5 | NEU | 2041-2060 | 1.552 | 1.959 |
| CanESM5 | NEU | 2041-2060 | 2.770 | 1.959 |
| CESM2(CMIP6) | NEU | 2041-2060 | 1.095 | 1.959 |
| E3SMv2 | NEU | 2041-2060 | 2.978 | 1.959 |
| MPI-ESM1-2-LR | NEU | 2041-2060 | 1.399 | 1.959 |
| ACCESS-ESM1-5 | NEU | 2081-2100 | 3.776 | 4.022 |
| CanESM5 | NEU | 2081-2100 | 5.429 | 4.022 |
| CESM2(CMIP6) | NEU | 2081-2100 | 2.237 | 4.022 |
| E3SMv2 | NEU | 2081-2100 | 6.084 | 4.022 |
| MPI-ESM1-2-LR | NEU | 2081-2100 | 2.585 | 4.022 |
| ACCESS-ESM1-5 | WCE | 2021-2040 | 1.472 | 1.379 |
| CanESM5 | WCE | 2021-2040 | 1.827 | 1.379 |
| CESM2(CMIP6) | WCE | 2021-2040 | 1.002 | 1.379 |
| E3SMv2 | WCE | 2021-2040 | 1.720 | 1.379 |
| MPI-ESM1-2-LR | WCE | 2021-2040 | 0.875 | 1.379 |
| ACCESS-ESM1-5 | WCE | 2041-2060 | 2.649 | 2.606 |
| CanESM5 | WCE | 2041-2060 | 3.317 | 2.606 |
| CESM2(CMIP6) | WCE | 2041-2060 | 2.181 | 2.606 |
| E3SMv2 | WCE | 2041-2060 | 3.064 | 2.606 |
| MPI-ESM1-2-LR | WCE | 2041-2060 | 1.816 | 2.606 |
| ACCESS-ESM1-5 | WCE | 2081-2100 | 5.526 | 5.444 |
| CanESM5 | WCE | 2081-2100 | 6.556 | 5.444 |
| CESM2(CMIP6) | WCE | 2081-2100 | 4.749 | 5.444 |
| E3SMv2 | WCE | 2081-2100 | 6.453 | 5.444 |
| MPI-ESM1-2-LR | WCE | 2081-2100 | 3.936 | 5.444 |

### 5.4 Internal and Model Uncertainty Magnitudes

Internal, model, and total uncertainty magnitudes are reported as both variance and standard deviation.

| region | period | Internal variance (C^2) | Internal SD (C) | Model variance (C^2) | Model SD (C) | Total variance (C^2) | Total SD (C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MED | 2021-2040 | 0.028 | 0.168 | 0.150 | 0.387 | 0.178 | 0.422 |
| MED | 2041-2060 | 0.038 | 0.195 | 0.325 | 0.570 | 0.363 | 0.602 |
| MED | 2081-2100 | 0.037 | 0.193 | 1.071 | 1.035 | 1.109 | 1.053 |
| NEU | 2021-2040 | 0.082 | 0.287 | 0.324 | 0.569 | 0.406 | 0.637 |
| NEU | 2041-2060 | 0.103 | 0.321 | 0.731 | 0.855 | 0.834 | 0.913 |
| NEU | 2081-2100 | 0.095 | 0.309 | 2.886 | 1.699 | 2.982 | 1.727 |
| WCE | 2021-2040 | 0.089 | 0.299 | 0.180 | 0.425 | 0.270 | 0.519 |
| WCE | 2041-2060 | 0.093 | 0.305 | 0.381 | 0.617 | 0.474 | 0.688 |
| WCE | 2081-2100 | 0.112 | 0.335 | 1.254 | 1.120 | 1.366 | 1.169 |

### 5.5 Prediction Ranges

The quantiles below are computed from the equal-model-weighted mixture distribution over all model-member warming values, so the 90% width reflects both internal variability and model uncertainty under fixed SSP370.

| region | period | Mean warming (C) | Q05 (C) | Q50 (C) | Q95 (C) | 90% width (C) |
| --- | --- | --- | --- | --- | --- | --- |
| MED | 2021-2040 | 1.289 | 0.665 | 1.363 | 1.839 | 1.174 |
| MED | 2041-2060 | 2.409 | 1.613 | 2.455 | 3.239 | 1.626 |
| MED | 2081-2100 | 4.943 | 3.661 | 4.620 | 6.373 | 2.712 |
| NEU | 2021-2040 | 0.983 | 0.106 | 0.928 | 1.865 | 1.759 |
| NEU | 2041-2060 | 1.959 | 0.816 | 1.676 | 3.188 | 2.372 |
| NEU | 2081-2100 | 4.022 | 1.979 | 3.750 | 6.239 | 4.260 |
| WCE | 2021-2040 | 1.379 | 0.655 | 1.417 | 2.089 | 1.434 |
| WCE | 2041-2060 | 2.606 | 1.636 | 2.722 | 3.499 | 1.863 |
| WCE | 2081-2100 | 5.444 | 3.768 | 5.558 | 6.787 | 3.019 |

### 5.6 Robustness Diagnostics

Average bootstrap CI width by metric:

| Metric | Mean 95% CI width |
| --- | --- |
| exceedance_probability_2c | 0.266 |
| exceedance_probability_3c | 0.259 |
| internal_contribution | 0.519 |
| internal_sd | 0.124 |
| internal_snr | 8.167 |
| model_contribution | 0.519 |
| total_sd | 0.629 |
| total_snr | 5.006 |

Full-vs-balanced comparison for total SD and total SNR:

| region | period | Full total SD | Balanced total SD | Full total SNR | Balanced total SNR |
| --- | --- | --- | --- | --- | --- |
| MED | 2021-2040 | 0.422 | 0.423 | 3.054 | 3.050 |
| MED | 2041-2060 | 0.602 | 0.601 | 4.000 | 4.013 |
| MED | 2081-2100 | 1.053 | 1.054 | 4.694 | 4.691 |
| NEU | 2021-2040 | 0.637 | 0.635 | 1.543 | 1.556 |
| NEU | 2041-2060 | 0.913 | 0.909 | 2.145 | 2.161 |
| NEU | 2081-2100 | 1.727 | 1.724 | 2.329 | 2.335 |
| WCE | 2021-2040 | 0.519 | 0.519 | 2.656 | 2.667 |
| WCE | 2041-2060 | 0.688 | 0.685 | 3.785 | 3.809 |
| WCE | 2081-2100 | 1.169 | 1.171 | 4.657 | 4.652 |

### 5.7 Figures

![Figure 1. Study region map (NEU, WCE, MED)](../figures/main/fig01_study_region_map.svg)

![Figure 2. Regional JJA Warming across Future Periods](../figures/main/fig02_regional_jja_warming_timeseries.svg)

![Figure 3. Model-specific forced response](../figures/main/fig03_model_forced_response.svg)

![Figure 4. Internal variability by region and period](../figures/main/fig04_internal_variability.svg)

![Figure 5. Model uncertainty by region and period](../figures/main/fig05_model_uncertainty.svg)

![Figure 6. Stacked uncertainty contribution rates](../figures/main/fig06_uncertainty_decomposition.svg)

![Figure 7. Total uncertainty heatmap](../figures/main/fig07_total_uncertainty_heatmap.svg)

![Figure 8. Warming distributions and equal-model-weighted mixture prediction ranges](../figures/main/fig08_warming_distribution_prediction_ranges.svg)

![Figure 9. Total-uncertainty SNR](../figures/main/fig09_total_snr.svg)

![Figure 10. Internal-variability-only SNR](../figures/main/fig10_internal_snr.svg)

![Figure 11. Threshold exceedance probability](../figures/main/fig11_threshold_exceedance_probability.svg)

![Figure 12. Regional-temporal internal SD comparison](../figures/main/fig12_regional_temporal_internal_sd.svg)

![Figure 13. Regional-temporal total SD comparison](../figures/main/fig13_regional_temporal_total_sd.svg)

![Figure 14. Regional-temporal internal contribution](../figures/main/fig14_regional_temporal_internal_contribution.svg)

![Figure 15a. Threshold-centered signal-to-noise ratio and exceedance probability](../figures/main/fig15a_threshold_centered_snr_exceedance_probability.svg)

![Figure 15b. Mid-century regional warming distributions relative to 2°C and 3°C thresholds](../figures/main/fig15b_mid_century_warming_distribution_thresholds.svg)

![Figure 16. Bootstrap CI for uncertainty metrics](../figures/appendix/fig16_bootstrap_ci_uncertainty_metrics.svg)

![Figure 17. Bootstrap CI for SNR and threshold probability](../figures/appendix/fig17_bootstrap_ci_snr_threshold_probability.svg)

![Figure 18. Balanced 20-member sensitivity](../figures/appendix/fig18_balanced_20_member_sensitivity.svg)

## 5. Discussion

The generated outputs show a consistent increase in warming magnitude from P1 to P3 across all three regions. Near-term uncertainty can retain a notable internal-variability share (for example, 33.112% in WCE P1), while long-term results are dominated by model contribution (up to 96.802% in NEU P3). Total SNR rises with stronger forced warming but remains distinct from internal-only SNR, reinforcing that total fixed-scenario uncertainty still matters for risk interpretation.

## 6. Conclusion

This Step 09 report compiles workflow-aligned outputs for MMLEAv2 regional JJA warming uncertainty under SSP370 without introducing invented values. Results are sourced from generated CSV tables and existing figures, preserving equal model weighting, internal-vs-model uncertainty decomposition, SNR diagnostics, threshold exceedance probabilities, and robustness checks.

References: see report/references.bib
