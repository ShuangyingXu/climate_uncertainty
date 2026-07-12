# Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2

## 1. Project Aim

This seminar project studies uncertainty in projected regional summer temperature change over selected European IPCC AR6 reference regions. The project is framed as a statistical uncertainty analysis rather than only a warming-magnitude calculation. It uses a multi-model large ensemble structure to estimate how much of the uncertainty in regional JJA mean temperature change is associated with internal climate variability and how much is associated with differences between climate models.

The central question is:

> For regional JJA mean temperature change, how much of the fixed-scenario projection uncertainty comes from internal climate variability, and how much comes from differences between climate models?

The core decomposition is:

$$
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
$$

Here:

- $R$ denotes an IPCC AR6 reference region;
- $P$ denotes a future time period;
- $U_{\mathrm{internal},R,P}$ denotes uncertainty from internal climate variability;
- $U_{\mathrm{model},R,P}$ denotes uncertainty from differences between climate models.

The forcing pathway is fixed as:

$$
s=\mathrm{SSP370}.
$$

Scenario uncertainty is not estimated in this fixed-scenario design. The analysis focuses on the uncertainty structure that can be identified from the selected MMLEAv2 CMIP6/SSP370 large-ensemble models.

The analysis follows this logic:

```text
Regional JJA temperature change
-> uncertainty decomposition
-> regional and temporal comparison of internal variability and total uncertainty
-> signal-to-noise analysis
-> threshold exceedance probability
-> robustness assessment
```

---

## 2. Core Research Questions

The report is organized around three research questions. These questions connect climate interpretation with statistical targets, so that the project evaluates warming magnitude, uncertainty size, uncertainty sources, signal clarity, and threshold-related risk in one coherent framework.

| Research question | Statistical targets | Climate interpretation |
|---|---|---|
| RQ1. How much does regional JJA mean temperature increase relative to the IPCC AR6 recent-past baseline across European reference regions and future periods? | $\overline{Y}_{\cdot,R,P}$ | Regional and temporal pattern of summer warming magnitude |
| RQ2. How large are internal variability, model uncertainty, and total uncertainty, and how do their contribution rates differ across regions and periods? | $U_{\mathrm{internal},R,P}$, $U_{\mathrm{model},R,P}$, $U_{\mathrm{total},R,P}$, $C_{\mathrm{internal},R,P}$, $C_{\mathrm{model},R,P}$ | Size and source of fixed-scenario projection uncertainty, with emphasis on internal variability and total uncertainty |
| RQ3. Is the warming signal clear relative to internal variability and total uncertainty, and how is this signal clarity connected to threshold exceedance probabilities? | $\mathrm{SNR}^{\mathrm{internal}}_{R,P}$, $\mathrm{SNR}^{\mathrm{total}}_{R,P}$, $p_{R,P}(\theta)$ | Whether the warming signal has emerged from noise and how uncertainty affects warming-threshold risk |

---

## 3. Uncertainty Framework

Climate projection uncertainty can be separated into components with different statistical meanings. In this report, the fixed-scenario analysis focuses on internal variability and model uncertainty.

| Uncertainty source | Meaning | Role in this report |
|---|---|---|
| Internal variability | Natural variability of the climate system under the same model and same external forcing | Estimated from within-model ensemble spread |
| Model uncertainty | Differences in model structure, parameterization, and forced response | Estimated from spread across model-specific ensemble means |
| Scenario uncertainty | Differences caused by future forcing pathways | Not estimated because the analysis fixes SSP370 |

A useful statistical representation is:

$$
Y_{m,r,R,P}
=
\mu_{R,P}
+a_{m,R,P}
+\varepsilon_{m,r,R,P},
$$

where:

- $Y_{m,r,R,P}$ is the JJA mean temperature change for model $m$, ensemble member $r$, region $R$, and period $P$;
- $\mu_{R,P}$ is the multi-model mean forced response;
- $a_{m,R,P}$ is the model-specific deviation from the multi-model mean;
- $\varepsilon_{m,r,R,P}$ is the member-specific deviation associated with internal variability.

The variance of $\varepsilon_{m,r,R,P}$ is used to estimate internal variability, while the variance of $a_{m,R,P}$ is used to estimate model uncertainty.

---

## 4. Study Design Summary

| Component | Design used in this report |
|---|---|
| Dataset | MMLEAv2 |
| Variable | $tas$ |
| Scenario | SSP370 |
| Indicator | Regional JJA mean temperature change |
| Baseline period | $P_0=1995\text{--}2014$ |
| Near-term period | $P_1=2021\text{--}2040$ |
| Mid-term period | $P_2=2041\text{--}2060$ |
| Long-term period | $P_3=2081\text{--}2100$ |
| Regions | NEU, WCE, MED, EEU |
| Models | ACCESS-ESM1-5, CanESM5, CESM2(CMIP6), E3SMv2, MPI-ESM1-2-LR |
| Members | 40, 25, 50, 21, 30 |
| Total members | 166 |
| Main uncertainty sources | Internal variability and model uncertainty |
| Main statistical method | Hierarchical variance decomposition |
| Main comparison focus | Internal variability, total uncertainty, contribution rates, total SNR, internal-only SNR |
| Risk diagnostic | Threshold exceedance probability |
| Robustness assessment | Hierarchical bootstrap and balanced 20-member sensitivity analysis |

The baseline and future periods follow the IPCC AR6 time-slice logic. The period $1995\text{--}2014$ is used as the recent-past baseline, $2021\text{--}2040$ as the near-term period, $2041\text{--}2060$ as the mid-term period, and $2081\text{--}2100$ as the long-term period. This makes the temperature-change indicator and uncertainty results comparable to AR6-style climate projection summaries.

---

## 5. Dataset and Model Ensemble

### 5.1 Dataset

The dataset used in this report is **MMLEAv2: Multi-Model Large Ensemble Archive Version 2**. The variable is monthly near-surface air temperature:

$$
tas.
$$

The original monthly gridded temperature data are denoted as:

$$
T_{m,r,y,k,g},
$$

where:

- $m$ indexes the climate model;
- $r$ indexes the ensemble member;
- $y$ indexes the year;
- $k$ indexes the month;
- $g$ indexes the grid cell.

The multi-model large ensemble structure is essential for this project. Multiple members within the same model make it possible to estimate internal variability, and multiple models make it possible to estimate model uncertainty.

### 5.2 Model Ensemble

The analysis uses five CMIP6/SSP370 large-ensemble models from MMLEAv2:

| Model | Scenario | Members used | Analysis weight |
|---|---|---:|---:|
| ACCESS-ESM1-5 | SSP370 | 40 | $1/5$ |
| CanESM5 | SSP370 | 25 | $1/5$ |
| CESM2(CMIP6) | SSP370 | 50 | $1/5$ |
| E3SMv2 | SSP370 | 21 | $1/5$ |
| MPI-ESM1-2-LR | SSP370 | 30 | $1/5$ |

The number of models is:

$$
M=5.
$$

Member selection in this study follows the rules below:

- For CESM2, only 50 members with the original CMIP6 biomass-burning forcing are used.
- For CanESM5, only one set of 25 members (p1) with the same remapping method is used.
- For other models, all members are used if both historical data and future data are available.

The model-specific ensemble sizes are:

$$
n_m\in\{40,25,50,21,30\}.
$$

The total number of selected ensemble members is:

$$
N=40+25+50+21+30=166.
$$

Equal model weighting is used when combining model-level quantities. This avoids giving larger influence to models with more ensemble members.

### 5.3 Data Inventory Output

The data inventory table records the raw input data used before processing.

| Model | Scenario | Variable | Members used | Years required | File status |
|---|---|---|---:|---|---|
| ACCESS-ESM1-5 | SSP370 | $tas$ | 40 | 1995--2100 | ... |
| CanESM5 | SSP370 | $tas$ | 25 | 1995--2100 | ... |
| CESM2(CMIP6) | SSP370 | $tas$ | 50 | 1995--2100 | ... |
| E3SMv2 | SSP370 | $tas$ | 21 | 1995--2100 | ... |
| MPI-ESM1-2-LR | SSP370 | $tas$ | 30 | 1995--2100 | ... |

Output file:

```text
raw_data_inventory.csv
```

---

## 6. Study Regions and Time Periods

### 6.1 Regions

The report uses four European IPCC AR6 reference regions:

| Region code | Region name | Role in comparison |
|---|---|---|
| NEU | Northern Europe | Northern European uncertainty structure |
| WCE | Western and Central Europe | Central-western European uncertainty structure |
| MED | Mediterranean | Southern European summer-warming and heat-risk signal |
| EEU | Eastern Europe | Eastern European uncertainty structure |

The region set is:

$$
R\in\{\mathrm{NEU},\mathrm{WCE},\mathrm{MED},\mathrm{EEU}\}.
$$

### 6.2 Time Periods

The baseline and future periods are:

$$
P_0=1995\text{--}2014,
$$

$$
P_1=2021\text{--}2040,
$$

$$
P_2=2041\text{--}2060,
$$

$$
P_3=2081\text{--}2100.
$$

Here, $P_0$ is the recent-past baseline, $P_1$ is the near-term period, $P_2$ is the mid-term period, and $P_3$ is the long-term period.

### 6.3 Region and Period Outputs

The report includes a region-definition table and a study-region map.

| Output | Content | File name |
|---|---|---|
| Region definition table | Region codes, names, and interpretation roles | `region_definition_table.csv` |
| Study region map | NEU, WCE, MED, and EEU | `fig01_study_region_map.png` |
| Period definition table | Baseline and AR6-style future periods | `period_definition_table.csv` |

---

## 7. Data Preprocessing

Monthly gridded $tas$ data are converted into annual regional JJA mean temperature. This step creates the model-member-year-region table used by all later calculations.

### 7.1 Unit Handling

If $tas$ is stored in Kelvin, it is converted to degrees Celsius as:

$$
T(^\circ\mathrm{C})=T(\mathrm{K})-273.15.
$$

For temperature changes, the numerical difference is the same in Kelvin and degrees Celsius:

$$
\Delta T(^\circ\mathrm{C})=\Delta T(\mathrm{K}).
$$

### 7.2 JJA Mean Temperature

Northern Hemisphere summer is defined as June--July--August:

$$
\mathrm{JJA}=\{\mathrm{June},\mathrm{July},\mathrm{August}\},
$$

or equivalently:

$$
k\in\{6,7,8\}.
$$

The annual JJA mean temperature is calculated with day weighting:

$$
T^{\mathrm{JJA}}_{m,r,y,g}
=
\frac{30T_{m,r,y,6,g}+31T_{m,r,y,7,g}+31T_{m,r,y,8,g}}{92}.
$$

### 7.3 Regional Area Weights

For a grid cell $g$ with latitude $\phi_g$, the area weight is:

$$
w_g
=
\frac{\cos(\phi_g)}{\sum_{h\in R}\cos(\phi_h)}.
$$

The weights satisfy:

$$
\sum_{g\in R}w_g=1.
$$

The annual regional JJA mean temperature is:

$$
I_{m,r,y,R}
=
\sum_{g\in R}w_g T^{\mathrm{JJA}}_{m,r,y,g}.
$$

### 7.4 Preprocessing Output

| Model | Member | Year | Region | JJA mean temperature |
|---|---|---:|---|---:|
| ACCESS-ESM1-5 | r1 | 1995 | NEU | ... |
| ACCESS-ESM1-5 | r1 | 1995 | WCE | ... |
| ACCESS-ESM1-5 | r1 | 1995 | MED | ... |
| ACCESS-ESM1-5 | r1 | 1995 | EEU | ... |

Output file:

```text
annual_regional_jja_temperature.csv
```

---

## 8. Regional Summer Temperature Change Indicator

### 8.1 Baseline Mean

For the baseline period $P_0=1995\text{--}2014$, the baseline mean is:

$$
I_{m,r,P_0,R}
=
\frac{1}{|P_0|}\sum_{y\in P_0}I_{m,r,y,R}.
$$

The length of the baseline period is:

$$
|P_0|=20.
$$

### 8.2 Annual Anomaly

The annual regional JJA temperature anomaly is:

$$
\Delta I_{m,r,y,R}
=
I_{m,r,y,R}-I_{m,r,P_0,R}.
$$

### 8.3 Period-Mean Warming Indicator

For each future period $P\in\{P_1,P_2,P_3\}$, the period-mean regional JJA warming indicator is:

$$
Y_{m,r,R,P}
=
\frac{1}{|P|}\sum_{y\in P}\Delta I_{m,r,y,R}.
$$

This is the core response variable of the report. It represents regional JJA mean temperature change for model $m$, member $r$, region $R$, and future period $P$, relative to the 1995--2014 baseline.

### 8.4 Indicator Outputs

Baseline table:

| Model | Member | Region | Baseline period | Baseline JJA mean temperature |
|---|---|---|---|---:|
| ACCESS-ESM1-5 | r1 | NEU | 1995--2014 | ... |
| ACCESS-ESM1-5 | r1 | WCE | 1995--2014 | ... |
| ACCESS-ESM1-5 | r1 | MED | 1995--2014 | ... |
| ACCESS-ESM1-5 | r1 | EEU | 1995--2014 | ... |

Warming-indicator table:

| Model | Member | Region | Period | Baseline | Period-mean JJA warming |
|---|---|---|---|---|---:|
| ACCESS-ESM1-5 | r1 | NEU | 2021--2040 | 1995--2014 | ... |
| ACCESS-ESM1-5 | r1 | NEU | 2041--2060 | 1995--2014 | ... |
| ACCESS-ESM1-5 | r1 | NEU | 2081--2100 | 1995--2014 | ... |

Output files:

```text
baseline_regional_jja_temperature_1995_2014.csv
period_mean_regional_jja_warming.csv
```

Figure file:

```text
fig02_regional_jja_warming_timeseries.png
```

---

## 9. Forced Response Estimation

Large ensembles are useful because the ensemble mean of a single model can be interpreted as an estimate of that model's forced response. The spread around the model ensemble mean represents internal variability.

### 9.1 Model-Specific Forced Response

For each model $m$, the model ensemble mean warming is:

$$
\overline{Y}_{m,R,P}
=
\frac{1}{n_m}\sum_{r=1}^{n_m}Y_{m,r,R,P}.
$$

Here, $\overline{Y}_{m,R,P}$ is the model-specific forced warming estimate.

### 9.2 Multi-Model Mean Forced Response

The equally weighted multi-model mean forced response is:

$$
\overline{Y}_{\cdot,R,P}
=
\frac{1}{M}\sum_{m=1}^{M}\overline{Y}_{m,R,P},
$$

where $M=5$.

### 9.3 Forced-Response Output

| Model | Region | Period | Model ensemble mean warming | Multi-model mean warming |
|---|---|---|---:|---:|
| ACCESS-ESM1-5 | NEU | 2021--2040 | ... | ... |
| CanESM5 | NEU | 2021--2040 | ... | ... |
| CESM2(CMIP6) | NEU | 2021--2040 | ... | ... |

Output file:

```text
model_forced_response.csv
```

Figure file:

```text
fig03_model_forced_response.png
```

---

## 10. Uncertainty Decomposition

### 10.1 Internal Variability

Internal variability is estimated from the spread of ensemble members within the same model. It represents differences among possible climate trajectories under the same model and the same forcing pathway. This component is especially important for comparing near-term uncertainty across regions.

For each model, region, and period, the within-model variance is:

$$
s^2_{\mathrm{internal},m,R,P}
=
\frac{1}{n_m-1}
\sum_{r=1}^{n_m}
\left(Y_{m,r,R,P}-\overline{Y}_{m,R,P}\right)^2.
$$

Internal uncertainty is then calculated with equal model weighting:

$$
U_{\mathrm{internal},R,P}
=
\frac{1}{M}\sum_{m=1}^{M}s^2_{\mathrm{internal},m,R,P}.
$$

The standard-deviation form is:

$$
\sigma_{\mathrm{internal},R,P}
=
\sqrt{U_{\mathrm{internal},R,P}}.
$$

### 10.2 Model Uncertainty

Model uncertainty is estimated from the spread of model-specific forced responses. It represents structural or epistemic uncertainty caused by model-to-model differences.

For each region and period, the between-model variance is:

$$
U_{\mathrm{model},R,P}
=
\frac{1}{M-1}
\sum_{m=1}^{M}
\left(\overline{Y}_{m,R,P}-\overline{Y}_{\cdot,R,P}\right)^2.
$$

The standard-deviation form is:

$$
\sigma_{\mathrm{model},R,P}
=
\sqrt{U_{\mathrm{model},R,P}}.
$$

### 10.3 Total Uncertainty and Contribution Rates

Total fixed-scenario projection uncertainty is:

$$
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
$$

The corresponding total standard deviation is:

$$
\sigma_{\mathrm{total},R,P}
=
\sqrt{U_{\mathrm{total},R,P}}
=
\sqrt{U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}}.
$$

The contribution rates are:

$$
C_{\mathrm{internal},R,P}
=
\frac{U_{\mathrm{internal},R,P}}{U_{\mathrm{total},R,P}},
$$

$$
C_{\mathrm{model},R,P}
=
\frac{U_{\mathrm{model},R,P}}{U_{\mathrm{total},R,P}}.
$$

They satisfy:

$$
C_{\mathrm{internal},R,P}+C_{\mathrm{model},R,P}=1.
$$

These quantities form the central uncertainty-decomposition result. The report compares not only the magnitude of $U_{\mathrm{internal},R,P}$ and $U_{\mathrm{total},R,P}$, but also their contribution rates across regions and time periods.

### 10.4 Uncertainty-Decomposition Output

| Region | Period | Internal variance | Model variance | Total variance | Internal SD | Model SD | Total SD | Internal contribution | Model contribution |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2041--2060 | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2081--2100 | ... | ... | ... | ... | ... | ... | ... | ... |

Output files:

```text
internal_variability.csv
model_uncertainty.csv
uncertainty_decomposition.csv
```

Figure files:

```text
fig04_internal_variability.png
fig05_model_uncertainty.png
fig06_uncertainty_decomposition.png
fig07_total_uncertainty_heatmap.png
```

---

## 11. Interpreting Projection Uncertainty: Ranges, Signal Emergence, and Exceedance Risk

This section interprets one common warming distribution from three complementary uncertainty perspectives. All diagnostics are based on $Y_{m,r,R,P}$ under the fixed-scenario design, where spread within models reflects internal variability and spread across models reflects model uncertainty.

The diagnostics form a continuous interpretation chain:

$$
\mathrm{warming\ distribution}
\Rightarrow
\mathrm{prediction\ range}
\Rightarrow
\mathrm{SNR}
\Rightarrow
\mathrm{threshold\ exceedance\ probability}.
$$

In this chain, prediction ranges quantify how large uncertainty is in $^\circ\mathrm{C}$, SNR evaluates whether the mean warming signal is clear relative to uncertainty, and threshold exceedance probability translates the same uncertainty distribution into a risk-style exceedance statement.

| Diagnostic | Uncertainty perspective | Core question |
|---|---|---|
| Prediction range | Absolute spread of projected warming | How wide is the warming range? |
| SNR | Signal robustness relative to noise | Is the mean warming signal larger than uncertainty? |
| Threshold exceedance probability | Risk implication of distribution shape | How does uncertainty affect exceedance risk? |

### 11.1 Prediction Ranges as Measures of Projection Spread

Variance decomposition identifies where uncertainty comes from, while quantile ranges show how that uncertainty appears in projected warming units (degrees Celsius).

For each model, define the model-level quantile:

$$
Q_{q,m,R,P}
=
Q_q\left(Y_{m,1,R,P},Y_{m,2,R,P},\ldots,Y_{m,n_m,R,P}\right),
$$

where:

$$
q\in\{0.05,0.50,0.95\}.
$$

The equal-model-weighted quantile is:

$$
Q^{\mathrm{model\text{-}weighted}}_{q,R,P}
=
\frac{1}{M}\sum_{m=1}^{M}Q_{q,m,R,P}.
$$

The 90% prediction interval is:

$$
\mathrm{PI}_{90,R,P}
=
\left[Q^{\mathrm{model\text{-}weighted}}_{0.05,R,P},Q^{\mathrm{model\text{-}weighted}}_{0.95,R,P}\right].
$$

The 90% range width is:

$$
W_{90,R,P}
=
Q^{\mathrm{model\text{-}weighted}}_{0.95,R,P}
-
Q^{\mathrm{model\text{-}weighted}}_{0.05,R,P}.
$$

A wider prediction range usually indicates larger total uncertainty. For the same mean warming signal, a wider range generally lowers total SNR and makes threshold exceedance probabilities more sensitive to distributional spread.

Prediction-range output:

| Region | Period | Mean warming | 5% quantile | 50% quantile | 95% quantile | 90% range width |
|---|---|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | ... | ... | ... | ... | ... |
| NEU | 2041--2060 | ... | ... | ... | ... | ... |
| NEU | 2081--2100 | ... | ... | ... | ... | ... |

Output file:

```text
prediction_ranges.csv
```

Figure file:

```text
fig08_warming_distribution_prediction_ranges.png
```

### 11.2 Signal-to-Noise Ratios as Measures of Signal Robustness

SNR evaluates whether the warming signal is large relative to uncertainty. Even when the projected warming signal is positive, the signal can be less clear in regions or periods with larger internal variability or larger total uncertainty. The internal SNR and total SNR therefore indicate two levels of robustness: emergence from natural variability and robustness to overall fixed-scenario projection uncertainty.

The signal is the absolute multi-model mean warming:

$$
\mathrm{Signal}_{R,P}
=
\left|\overline{Y}_{\cdot,R,P}\right|.
$$

The total-uncertainty SNR is:

$$
\mathrm{SNR}^{\mathrm{total}}_{R,P}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sigma_{\mathrm{total},R,P}}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sqrt{U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}}}.
$$

This diagnostic evaluates whether the regional summer warming signal is large relative to total fixed-scenario projection uncertainty.

The internal-variability-only SNR is:

$$
\mathrm{SNR}^{\mathrm{internal}}_{R,P}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sigma_{\mathrm{internal},R,P}}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sqrt{U_{\mathrm{internal},R,P}}}.
$$

This diagnostic evaluates whether the forced warming signal has emerged from internal variability.

| SNR value | Interpretation |
|---|---|
| $\mathrm{SNR}<1$ | Noise is larger than the signal |
| $\mathrm{SNR}\approx1$ | Signal and noise are similar in size |
| $\mathrm{SNR}>1$ | Signal is larger than noise |
| $\mathrm{SNR}\gg1$ | Signal is very clear relative to noise |

SNR output:

| Region | Period | Mean warming | Internal SD | Total SD | Internal-only SNR | Total-uncertainty SNR |
|---|---|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | ... | ... | ... | ... | ... |
| NEU | 2041--2060 | ... | ... | ... | ... | ... |
| NEU | 2081--2100 | ... | ... | ... | ... | ... |

Output file:

```text
signal_to_noise_ratios.csv
```

Figure files:

```text
fig09_total_snr.png
fig10_internal_snr.png
```

### 11.3 Threshold Exceedance Probabilities as Risk-Based Uncertainty Metrics

Threshold exceedance probability translates the warming indicator into a risk-style result. The thresholds are regional warming thresholds relative to the 1995--2014 baseline.

Use:

$$
\theta\in\{2^\circ\mathrm{C},3^\circ\mathrm{C}\}.
$$

For each model, the exceedance probability is:

$$
p_{m,R,P}(\theta)
=
\frac{1}{n_m}
\sum_{r=1}^{n_m}
\mathbf{1}\left(Y_{m,r,R,P}>\theta\right),
$$

where $\mathbf{1}(\cdot)$ is the indicator function.

The equal-model-weighted exceedance probability is:

$$
p_{R,P}(\theta)
=
\frac{1}{M}
\sum_{m=1}^{M}p_{m,R,P}(\theta).
$$

Threshold probability depends on both the location and the spread of the warming distribution. Larger mean warming increases exceedance probability. Larger total uncertainty can either increase or decrease exceedance probability depending on whether the threshold lies above or below the mean. SNR helps interpret whether a high or low exceedance probability is supported by a clear signal or is strongly affected by uncertainty.

Together, Sections 11.1--11.3 connect uncertainty decomposition to practical interpretation: prediction ranges describe uncertainty magnitude, SNR describes signal clarity relative to uncertainty, and threshold probabilities describe uncertainty-sensitive exceedance risk.

Threshold-probability output:

| Region | Period | Threshold | Exceedance probability | Mean warming | Total SD | Total SNR |
|---|---|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | $2^\circ\mathrm{C}$ | ... | ... | ... | ... |
| NEU | 2021--2040 | $3^\circ\mathrm{C}$ | ... | ... | ... | ... |
| NEU | 2041--2060 | $2^\circ\mathrm{C}$ | ... | ... | ... | ... |

Output file:

```text
threshold_exceedance_probabilities.csv
```

Figure file:

```text
fig11_threshold_exceedance_probability.png
```

---

## 12. Regional and Temporal Comparison Strategy

The main results section compares the spatial and temporal structure of warming, internal variability, total uncertainty, contribution rates, SNR, and threshold probability. The interpretation emphasizes how internal variability and total uncertainty differ by region and period, and how these differences affect signal clarity and risk-style exceedance probabilities.

The quantities compared are:

$$
\overline{Y}_{\cdot,R,P},
$$

$$
U_{\mathrm{internal},R,P},\quad
U_{\mathrm{model},R,P},\quad
U_{\mathrm{total},R,P},
$$

$$
C_{\mathrm{internal},R,P},\quad
C_{\mathrm{model},R,P},
$$

$$
\mathrm{SNR}^{\mathrm{total}}_{R,P},\quad
\mathrm{SNR}^{\mathrm{internal}}_{R,P},
$$

and:

$$
p_{R,P}(\theta).
$$

### 12.1 Regional Comparison

For:

$$
R\in\{\mathrm{NEU},\mathrm{WCE},\mathrm{MED},\mathrm{EEU}\},
$$

the report compares:

- which region has the largest warming signal;
- which region has the largest internal variability;
- which region has the largest total uncertainty;
- which region has the highest internal-variability contribution rate;
- which region has the highest total SNR and internal-only SNR;
- whether MED shows stronger summer warming and higher threshold exceedance probability.

### 12.2 Temporal Comparison

For:

$$
P\in\{P_1,P_2,P_3\},
$$

the report compares:

- whether the warming signal increases from near term to long term;
- whether total uncertainty increases over time;
- whether internal variability is more important in the near term;
- whether model uncertainty becomes more important in the long term;
- whether total SNR increases over time;
- whether internal-only SNR is higher than total-uncertainty SNR;
- how threshold exceedance probabilities change as the signal-to-noise relationship changes.

### 12.3 Master Result Table

| Region | Period | Mean warming | Internal SD | Model SD | Total SD | Internal contribution | Model contribution | Internal-only SNR | Total SNR | $P(\Delta T>2^\circ\mathrm{C})$ | $P(\Delta T>3^\circ\mathrm{C})$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2041--2060 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2081--2100 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| WCE | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| MED | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| EEU | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

Output file:

```text
regional_temporal_comparison_summary.csv
```

Figure files:

```text
fig12_regional_temporal_internal_sd.png
fig13_regional_temporal_total_sd.png
fig14_regional_temporal_internal_contribution.png
fig15_snr_threshold_probability_comparison.png
```

---

## 13. Robustness Assessment

### 13.1 Hierarchical Bootstrap Confidence Intervals

Bootstrap confidence intervals add statistical uncertainty ranges to estimated uncertainty metrics, contribution rates, SNR values, and threshold probabilities. This matters because the report uses a finite number of models and unequal ensemble sizes. Bootstrap intervals show whether conclusions about internal variability, total uncertainty, contribution rates, signal clarity, and threshold exceedance probability are stable under resampling.

At bootstrap iteration $b$, resample models:

$$
m^{*(b)}_1,m^{*(b)}_2,\ldots,m^{*(b)}_M.
$$

Within each selected model, resample members:

$$
r^{*(b)}_1,r^{*(b)}_2,\ldots,r^{*(b)}_{n_m}.
$$

Then recalculate:

$$
U^{*(b)}_{\mathrm{internal},R,P},\quad
U^{*(b)}_{\mathrm{model},R,P},\quad
U^{*(b)}_{\mathrm{total},R,P},
$$

$$
C^{*(b)}_{\mathrm{internal},R,P},\quad
C^{*(b)}_{\mathrm{model},R,P},
$$

$$
\mathrm{SNR}^{\mathrm{total},*(b)}_{R,P},\quad
\mathrm{SNR}^{\mathrm{internal},*(b)}_{R,P},
$$

and:

$$
p^{*(b)}_{R,P}(\theta).
$$

The bootstrap iterations are:

$$
b=1,2,\ldots,B,
$$

with:

$$
B=1000.
$$

For any statistic $Q$, the 95% confidence interval is:

$$
\mathrm{CI}_{95\%}(Q)
=
\left[Q^*_{2.5\%},Q^*_{97.5\%}\right].
$$

Bootstrap output:

| Region | Period | Metric | Estimate | CI lower | CI upper |
|---|---|---|---:|---:|---:|
| NEU | 2021--2040 | Internal SD | ... | ... | ... |
| NEU | 2021--2040 | Total SD | ... | ... | ... |
| NEU | 2021--2040 | Internal contribution | ... | ... | ... |
| NEU | 2021--2040 | Total SNR | ... | ... | ... |
| NEU | 2021--2040 | Threshold probability above $2^\circ\mathrm{C}$ | ... | ... | ... |

Output file:

```text
bootstrap_confidence_intervals.csv
```

Figure files:

```text
fig16_bootstrap_ci_uncertainty_metrics.png
fig17_bootstrap_ci_snr_threshold_probability.png
```

### 13.2 Balanced 20-Member Sensitivity Analysis

The balanced 20-member sensitivity analysis checks whether the conclusions are affected by unequal ensemble sizes across models. The selected models have 40, 25, 50, 21, and 30 members, so this test is important for internal variability and total uncertainty, which can be sensitive to ensemble-size imbalance.

The full-member ensemble sizes are:

$$
n_m\in\{40,25,50,21,30\},
$$

with:

$$
N=166.
$$

For each model, randomly sample:

$$
n_m^{\mathrm{sub}}=20.
$$

This gives:

$$
M=5,
$$

$$
n_m^{\mathrm{sub}}=20,
$$

and:

$$
5\times20=100
$$

members per subsampling run.

Repeat the subsampling:

$$
b=1,2,\ldots,100.
$$

For each run, recalculate:

$$
U^{*(b)}_{\mathrm{internal}},\quad
U^{*(b)}_{\mathrm{model}},\quad
U^{*(b)}_{\mathrm{total}},
$$

$$
C^{*(b)}_{\mathrm{internal}},\quad
C^{*(b)}_{\mathrm{model}},
$$

and:

$$
\mathrm{SNR}^{\mathrm{total},*(b)},\quad
\mathrm{SNR}^{\mathrm{internal},*(b)}.
$$

Sensitivity-analysis output:

| Region | Period | Full internal SD | Balanced internal SD | Full total SD | Balanced total SD | Full internal contribution | Balanced internal contribution | Full total SNR | Balanced total SNR | Full internal SNR | Balanced internal SNR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NEU | 2021--2040 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2041--2060 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| NEU | 2081--2100 | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

Output file:

```text
balanced_20_member_sensitivity.csv
```

Figure file:

```text
fig18_balanced_20_member_sensitivity.png
```

If the full-member and balanced estimates are close, the report can state that the conclusions are robust to unequal ensemble sizes across models.

---

## 14. Figure Design

| Figure | Title | Main message |
|---:|---|---|
| 1 | Study region map | Shows NEU, WCE, MED, and EEU |
| 2 | Regional JJA warming time series and period means | Shows warming evolution and AR6-style periods |
| 3 | Model-specific forced response | Shows between-model differences in forced warming |
| 4 | Internal variability by region and period | Shows where internal variability is larger |
| 5 | Model uncertainty by region and period | Shows between-model uncertainty |
| 6 | Stacked uncertainty contribution rates | Shows internal versus model contribution to total uncertainty |
| 7 | Total uncertainty heatmap | Shows regional and temporal differences in total uncertainty |
| 8 | Future-period warming distributions and 90% prediction ranges | Shows intuitive warming spread |
| 9 | Total-uncertainty SNR | Shows signal clarity relative to total uncertainty |
| 10 | Internal-variability-only SNR | Shows signal emergence from internal variability |
| 11 | Threshold exceedance probability | Shows risk-style interpretation |
| 12 | Regional and temporal comparison of internal SD | Highlights internal-variability patterns |
| 13 | Regional and temporal comparison of total SD | Highlights total-uncertainty patterns |
| 14 | Regional and temporal comparison of internal contribution rate | Highlights uncertainty-source structure |
| 15 | Total SNR and threshold probability comparison | Links signal clarity to exceedance risk |
| 16 | Bootstrap confidence intervals for uncertainty metrics | Shows statistical robustness |
| 17 | Bootstrap confidence intervals for SNR and threshold probability | Shows uncertainty in diagnostics |
| 18 | Balanced 20-member sensitivity analysis | Tests robustness to ensemble-size imbalance |

---

## 15. Output File Structure

| Output category | Main content | Files |
|---|---|---|
| Data processing outputs | Regional JJA temperatures, baseline means, warming anomalies | `annual_regional_jja_temperature.csv`, `baseline_regional_jja_temperature_1995_2014.csv`, `period_mean_regional_jja_warming.csv` |
| Core analysis outputs | Forced response, internal variability, model uncertainty, total uncertainty, contribution rates | `model_forced_response.csv`, `internal_variability.csv`, `model_uncertainty.csv`, `uncertainty_decomposition.csv` |
| Diagnostic and risk outputs | Prediction ranges, total SNR, internal-only SNR, threshold probabilities | `prediction_ranges.csv`, `signal_to_noise_ratios.csv`, `threshold_exceedance_probabilities.csv` |
| Robustness outputs | Bootstrap confidence intervals and balanced 20-member sensitivity analysis | `bootstrap_confidence_intervals.csv`, `balanced_20_member_sensitivity.csv` |
| Report outputs | Main report, figures, appendix tables, bibliography | `seminar_report.md`, `figures/`, `appendix_tables.xlsx`, `references.bib` |

---

## 16. Report Structure

The final report is organized as follows.

### Abstract

Briefly state the dataset, variable, regions, AR6-style periods, uncertainty-decomposition method, SNR diagnostics, threshold probabilities, and the main results.

### 1. Introduction

Introduce climate projection uncertainty, the importance of regional summer temperature change, the distinction between internal variability and model uncertainty, and the role of SNR and threshold probability. End this section with the three research questions.

### 2. Data and Study Regions

Describe MMLEAv2, $tas$, SSP370, the model ensemble, member counts, equal model weighting, the four IPCC AR6 regions, and the AR6-style time periods.

### 3. Methods

Explain data preprocessing, JJA averaging, area weighting, baseline calculation, warming-indicator construction, forced-response estimation, uncertainty decomposition, SNR calculation, threshold exceedance probability, and robustness assessment.

### 4. Results

Present regional warming patterns, internal variability, model uncertainty, total uncertainty, contribution rates, SNR diagnostics, threshold probabilities, bootstrap confidence intervals, and balanced 20-member sensitivity results.

### 5. Discussion

Interpret how uncertainty structure differs across regions and periods. Discuss whether internal variability is more important in the near term, whether model uncertainty becomes more prominent in the long term, and how total uncertainty affects signal clarity and threshold-related risk.

### 6. Conclusion

Summarize the main statistical and climate findings. The conclusion connects the full workflow: MMLEAv2 data, regional JJA warming indicator, uncertainty decomposition, SNR diagnostics, threshold probabilities, and robustness checks.

---

## 17. Formula Summary

### 17.1 JJA Summer Mean Temperature

$$
T^{\mathrm{JJA}}_{m,r,y,g}
=
\frac{30T_{m,r,y,6,g}+31T_{m,r,y,7,g}+31T_{m,r,y,8,g}}{92}.
$$

### 17.2 Regional Area-Weighted Mean

$$
I_{m,r,y,R}
=
\sum_{g\in R}w_g T^{\mathrm{JJA}}_{m,r,y,g},
$$

where:

$$
w_g
=
\frac{\cos(\phi_g)}{\sum_{h\in R}\cos(\phi_h)}.
$$

### 17.3 Historical Baseline

$$
I_{m,r,P_0,R}
=
\frac{1}{|P_0|}
\sum_{y\in P_0}I_{m,r,y,R},
\qquad
P_0=1995\text{--}2014.
$$

### 17.4 Annual Temperature Anomaly

$$
\Delta I_{m,r,y,R}
=
I_{m,r,y,R}-I_{m,r,P_0,R}.
$$

### 17.5 Future-Period Warming Indicator

$$
Y_{m,r,R,P}
=
\frac{1}{|P|}
\sum_{y\in P}\Delta I_{m,r,y,R}.
$$

### 17.6 Model Ensemble Mean

$$
\overline{Y}_{m,R,P}
=
\frac{1}{n_m}
\sum_{r=1}^{n_m}Y_{m,r,R,P}.
$$

### 17.7 Multi-Model Mean

$$
\overline{Y}_{\cdot,R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}\overline{Y}_{m,R,P}.
$$

### 17.8 Internal Variability

$$
s^2_{\mathrm{internal},m,R,P}
=
\frac{1}{n_m-1}
\sum_{r=1}^{n_m}
\left(Y_{m,r,R,P}-\overline{Y}_{m,R,P}\right)^2.
$$

$$
U_{\mathrm{internal},R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}s^2_{\mathrm{internal},m,R,P}.
$$

### 17.9 Model Uncertainty

$$
U_{\mathrm{model},R,P}
=
\frac{1}{M-1}
\sum_{m=1}^{M}
\left(\overline{Y}_{m,R,P}-\overline{Y}_{\cdot,R,P}\right)^2.
$$

### 17.10 Total Uncertainty

$$
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}.
$$

### 17.11 Total Standard Deviation

$$
\sigma_{\mathrm{total},R,P}
=
\sqrt{U_{\mathrm{total},R,P}}.
$$

### 17.12 Contribution Rates

$$
C_{\mathrm{internal},R,P}
=
\frac{U_{\mathrm{internal},R,P}}{U_{\mathrm{total},R,P}},
\qquad
C_{\mathrm{model},R,P}
=
\frac{U_{\mathrm{model},R,P}}{U_{\mathrm{total},R,P}}.
$$

### 17.13 Total-Uncertainty SNR

$$
\mathrm{SNR}^{\mathrm{total}}_{R,P}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sqrt{U_{\mathrm{internal},R,P}+U_{\mathrm{model},R,P}}}.
$$

### 17.14 Internal-Variability-Only SNR

$$
\mathrm{SNR}^{\mathrm{internal}}_{R,P}
=
\frac{\left|\overline{Y}_{\cdot,R,P}\right|}{\sqrt{U_{\mathrm{internal},R,P}}}.
$$

### 17.15 Threshold Exceedance Probability

$$
p_{m,R,P}(\theta)
=
\frac{1}{n_m}
\sum_{r=1}^{n_m}
\mathbf{1}\left(Y_{m,r,R,P}>\theta\right).
$$

$$
p_{R,P}(\theta)
=
\frac{1}{M}
\sum_{m=1}^{M}p_{m,R,P}(\theta).
$$

---

## 18. One-Paragraph Summary

This report uses five CMIP6/SSP370 large-ensemble models from MMLEAv2, with 166 selected ensemble members in total, to calculate regional JJA mean temperature change in the European IPCC AR6 reference regions NEU, WCE, MED, and EEU relative to the 1995--2014 recent-past baseline. It decomposes total fixed-scenario projection uncertainty into internal variability and model uncertainty, compares internal variability and total uncertainty across near-term, mid-term, and long-term periods, and evaluates signal clarity and risk using total-uncertainty SNR, internal-variability-only SNR, and threshold exceedance probabilities. Bootstrap confidence intervals and balanced 20-member sensitivity analysis are used to assess the robustness of the uncertainty estimates and derived diagnostics.

## References

- IPCC AR6 Working Group I, Chapter 4: Future Global Climate: Scenario-Based Projections and Near-Term Information.
- IPCC AR6 Interactive Atlas: Regional information and future time slices.
