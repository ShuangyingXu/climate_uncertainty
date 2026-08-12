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



### Result-based interpretation of the project aim

The generated outputs support the project aim. The analysis successfully follows the intended chain from regional JJA temperature change to uncertainty decomposition, signal-to-noise diagnostics, threshold exceedance probability, and robustness assessment. The central empirical finding is that regional summer warming increases strongly over time under the fixed SSP370 design, while total fixed-scenario projection uncertainty is increasingly dominated by model uncertainty rather than internal variability. This conclusion is consistent across the core result tables, diagnostic tables, and robustness outputs.

## 2. Core Research Questions

The report is organized around three research questions. These questions connect climate interpretation with statistical targets, so that the project evaluates warming magnitude, uncertainty size, uncertainty sources, signal clarity, and threshold-related risk in one coherent framework.

| Research question | Statistical targets | Climate interpretation |
|---|---|---|
| RQ1. How much does regional JJA mean temperature increase relative to the IPCC AR6 recent-past baseline across European reference regions and future periods? | $\overline{Y}_{\cdot,R,P}$ | Regional and temporal pattern of summer warming magnitude |
| RQ2. How large are internal variability, model uncertainty, and total uncertainty, and how do their contribution rates differ across regions and periods? | $U_{\mathrm{internal},R,P}$, $U_{\mathrm{model},R,P}$, $U_{\mathrm{total},R,P}$, $C_{\mathrm{internal},R,P}$, $C_{\mathrm{model},R,P}$ | Size and source of fixed-scenario projection uncertainty, with emphasis on internal variability and total uncertainty |
| RQ3. Is the warming signal clear relative to internal variability and total uncertainty, and how is this signal clarity connected to threshold exceedance probabilities? | $\mathrm{SNR}^{\mathrm{internal}}_{R,P}$, $\mathrm{SNR}^{\mathrm{total}}_{R,P}$, $p_{R,P}(\theta)$ | Whether the warming signal has emerged from noise and how uncertainty affects warming-threshold risk |

---



### Result-based output analysis for the research questions

The current outputs answer the three research questions in a coherent sequence. RQ1 is addressed by the regional warming indicator and Figure 2, which show a monotonic increase in JJA warming from 2021--2040 to 2081--2100 in all three regions. RQ2 is addressed by the uncertainty-decomposition outputs and Figures 4--7, which show that model uncertainty dominates total uncertainty in all region-period combinations and becomes especially dominant by the late century. RQ3 is addressed by prediction ranges, SNR, and threshold exceedance probabilities in Figures 8--11 and Figure 15, which translate the uncertainty decomposition into signal clarity and risk-style interpretation.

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



### Result-based interpretation of the uncertainty framework

The output tables confirm the intended hierarchical interpretation of uncertainty. Within-model member spread produces the internal-variability component, while differences between model-specific ensemble means produce the model-uncertainty component. The decomposition is numerically consistent: for every region and period, total variance equals the sum of internal variance and model variance. The results also show that the additive framework is interpretively useful, because internal variability remains relatively stable while model uncertainty increases strongly with future lead time.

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
| Regions | NEU, WCE, MED |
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



### Result-based interpretation of the study design

The implemented design matches the workflow. The processed and metadata outputs contain five SSP370 models, 166 selected members in total, three European regions, and three future time periods relative to the 1995--2014 baseline. The member counts are 40 for ACCESS-ESM1-5, 25 for CanESM5, 50 for CESM2(CMIP6), 21 for E3SMv2, and 30 for MPI-ESM1-2-LR. Equal model weighting is therefore important, because otherwise CESM2(CMIP6) and ACCESS-ESM1-5 would receive more influence simply because they have more members.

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



#### Output analysis based on the current data inventory

The data inventory output confirms that the selected raw inputs are complete for the planned analysis. All five models have file status marked as `ok`, the variable is `tas`, the scenario is SSP370, and the required analysis period is 1995--2100. The selected-model output also confirms the unequal ensemble sizes and the equal analysis weight of 0.2 for each model. This means the subsequent analysis is based on a complete and balanced-by-model input design, even though the raw number of members differs across models.

## 6. Study Regions and Time Periods

### 6.1 Regions

The report uses three European IPCC AR6 reference regions:

| Region code | Region name | Role in comparison |
|---|---|---|
| NEU | Northern Europe | Northern European uncertainty structure |
| WCE | Western and Central Europe | Central-western European uncertainty structure |
| MED | Mediterranean | Southern European summer-warming and heat-risk signal |

The region set is:

$$
R\in\{\mathrm{NEU},\mathrm{WCE},\mathrm{MED}\}.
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
| Study region map | NEU, WCE, and MED | `fig01_study_region_map.svg` |
| Period definition table | Baseline and AR6-style future periods | `period_definition_table.csv` |

---



#### Output and figure analysis for regions and periods

The region and period outputs are consistent with the intended study domain. Figure 1 identifies the three European IPCC AR6 reference regions used in the report: NEU, WCE, and MED. The figure is mainly a design-validation figure: it confirms the spatial units over which regional JJA mean temperatures are aggregated. The three regions provide a useful north--central--south European comparison, with MED representing a warmer southern summer climate, WCE representing central-western Europe, and NEU representing a cooler northern European climate.

The period definitions are also consistent with the workflow. The baseline period is 1995--2014, and the future periods are 2021--2040, 2041--2060, and 2081--2100. This time-slice structure allows the results to be interpreted as near-term, mid-term, and long-term changes relative to a recent-past reference climate.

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

Output file:

```text
annual_regional_jja_temperature.csv
```

---



#### Output analysis based on processed data

The preprocessing output is complete after adding the processed files. The annual regional JJA anomaly table contains 52,788 rows, which matches the expected structure of 166 members multiplied by 3 regions and 106 years from 1995 to 2100. The baseline table contains 498 rows, matching 166 members multiplied by 3 regions. The processed data contain no missing values in the key analysis fields.

The baseline regional JJA temperatures are physically plausible. The mean baseline JJA temperature is about 25.02 °C in MED, 19.22 °C in WCE, and 12.22 °C in NEU. This follows the expected south-to-north European temperature gradient. The baseline anomaly check is also successful: during 1995--2014, the mean annual anomaly for each model-member-region is effectively zero, with only floating-point numerical error. This confirms that the baseline subtraction step was implemented correctly.

One practical note is that the actual processed file `annual_regional_jja_anomalies.csv` combines the annual JJA temperature, the baseline mean, and the annual anomaly in one table. This is analytically valid, but for strict consistency with the workflow file name, an additional simplified export named `annual_regional_jja_temperature.csv` could be created with only `model`, `member`, `year`, `region`, and `jja_mean_temperature`.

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
fig02_regional_jja_warming_timeseries.svg
```

---



#### Output and figure analysis for the warming indicator

The warming-indicator output is complete and internally consistent. The file `period_mean_regional_jja_warming.csv` contains 1,494 rows, which matches 166 members multiplied by 3 regions and 3 future periods. Recomputing period means from the annual anomaly table reproduces the period-mean warming values, so the annual-to-period aggregation is consistent.

Figure 2 shows that regional JJA warming increases monotonically across all three periods. The multi-model mean warming increases from about 1.29 °C to 4.94 °C in MED, from about 0.98 °C to 4.02 °C in NEU, and from about 1.38 °C to 5.44 °C in WCE. WCE has the strongest long-term warming signal, followed by MED and then NEU. This figure provides the main answer to RQ1: all regions warm substantially, but the magnitude of warming differs across regions.

The step output therefore works as the central response variable for the rest of the project. All later uncertainty decomposition, SNR, prediction range, and threshold-probability results are derived from this model-member-period warming indicator.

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
fig03_model_forced_response.svg
```

---



#### Output and figure analysis for forced response

The forced-response output is consistent with the member-level period warming table. For each model, the model ensemble mean warming can be recomputed from the selected ensemble members, and the equal-model-weighted multi-model mean can then be derived from the five model means.

Figure 3 shows clear differences among model-specific forced responses. These between-model differences become larger by the late-century period. In 2081--2100, the model range is especially large in NEU: CESM2(CMIP6) gives a relatively low forced warming of about 2.24 °C, while E3SMv2 gives about 6.08 °C. The late-century model range is also large in MED, from about 3.81 °C in MPI-ESM1-2-LR to about 6.22 °C in CanESM5, and in WCE, from about 3.94 °C in MPI-ESM1-2-LR to about 6.56 °C in CanESM5.

This step explains the source of model uncertainty. The spread among model-specific ensemble means is not a preprocessing artifact; it is a substantive climate-model difference in the forced warming response. Therefore, Figure 3 provides the bridge between the warming indicator in Step 8 and the model-uncertainty component in Step 10.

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
fig04_internal_variability.svg
fig05_model_uncertainty.svg
fig06_uncertainty_decomposition.svg
fig07_total_uncertainty_heatmap.svg
```

---



#### Output and figure analysis for uncertainty decomposition

The uncertainty-decomposition outputs are numerically consistent with the workflow formulas. For every region and period, total variance equals internal variance plus model variance, and total SD is the square root of total variance. The contribution percentages also sum to 100% within each region-period combination.

Figure 4 shows internal variability as an internal SD. MED has the lowest internal SD, about 0.17--0.20 °C across periods. NEU and WCE have higher internal SDs, roughly 0.29--0.34 °C. The important interpretation is that internal variability differs by region but does not increase strongly over time. It behaves more like a relatively stable background noise component.

Figure 5 shows model uncertainty as model SD. This component increases substantially with time. NEU has the largest late-century model SD, about 1.70 °C, which explains why NEU later has the largest total uncertainty. MED and WCE also show increasing model SD, reaching about 1.04 °C and 1.12 °C respectively by 2081--2100.

Figure 6 shows the uncertainty contribution rates. Model uncertainty dominates in all region-period combinations. In 2021--2040, the model contribution is already about 84.2% in MED, 79.8% in NEU, and 66.9% in WCE. By 2081--2100, it rises to about 96.6% in MED, 96.8% in NEU, and 91.8% in WCE. The internal contribution therefore decreases over time, even though internal variability remains physically meaningful.

Figure 7 summarizes total uncertainty. Total SD increases from near term to long term in all regions. The largest total SD occurs in NEU in 2081--2100, at about 1.73 °C. This means NEU does not have the highest mean warming, but it has the widest fixed-scenario uncertainty spread. The main conclusion of Step 10 is therefore that long-term total uncertainty is driven primarily by model uncertainty, not by increasing internal variability.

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

Define the equal-model-weighted mixture distribution over all model-member warming indicators:

$$
F_{R,P}(y)
=
\frac{1}{M}
\sum_{m=1}^{M}
\frac{1}{n_m}
\sum_{r=1}^{n_m}
\mathbf{1}\left(Y_{m,r,R,P}\le y\right).
$$

This construction gives each model the same total weight ($1/M$), so models with more ensemble members do not dominate the distribution.

Quantiles are then defined from this mixture CDF:

$$
Q_{q,R,P}
=
F^{-1}_{R,P}(q),
\qquad
q\in\{0.05,0.50,0.95\}.
$$

The 90% prediction interval is:

$$
\mathrm{PI}_{90,R,P}
=
\left[Q_{0.05,R,P},Q_{0.95,R,P}\right].
$$

The 90% range width is:

$$
W_{90,R,P}
=
Q_{0.95,R,P}-Q_{0.05,R,P}.
$$

Under this definition, prediction ranges represent fixed-scenario projection spread from both internal variability (within-model member spread) and model uncertainty (between-model forced-response differences). A wider prediction range usually indicates larger total uncertainty. For the same mean warming signal, a wider range generally lowers total SNR and makes threshold exceedance probabilities more sensitive to distributional spread.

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
fig08_warming_distribution_prediction_ranges.svg
```



#### Output and figure analysis for prediction ranges

The prediction-range output translates the variance decomposition into warming units. Figure 8 shows the equal-model-weighted warming distributions and their 90% prediction ranges. The ranges widen from the near term to the long term, which is consistent with the increase in total uncertainty.

The widest 90% prediction range occurs in NEU in 2081--2100, with a width of about 4.26 °C. WCE also has a wide late-century range of about 3.02 °C, while MED has a late-century range of about 2.71 °C. The figure shows that a region can have a lower mean warming but a larger projection spread: NEU warms less than WCE in the multi-model mean, but its late-century distribution is wider because model differences are larger.

The prediction-range result is useful for report interpretation because it presents uncertainty directly in degrees Celsius. It confirms the same message as the total-SD heatmap: long-term uncertainty grows, and NEU has the broadest late-century projection range among the three regions.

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
fig09_total_snr.svg
fig10_internal_snr.svg
```



#### Output and figure analysis for SNR

The SNR output shows two levels of signal clarity. Figure 9 presents total-uncertainty SNR, while Figure 10 presents internal-variability-only SNR.

Figure 9 shows that total SNR is greater than 1 in all regions and periods, meaning that the mean warming signal is larger than total fixed-scenario uncertainty. However, total SNR is lowest in NEU, with values of about 1.54, 2.15, and 2.33 from near term to long term. MED and WCE have higher long-term total SNRs, about 4.69 and 4.66 respectively. This means the warming signal is clearest relative to total uncertainty in MED and WCE, and least clear in NEU.

Figure 10 shows that internal SNR is much higher than total SNR. By 2081--2100, internal SNR reaches about 25.62 in MED, 13.03 in NEU, and 16.24 in WCE. This indicates that the forced warming signal has clearly emerged from internal variability. The large gap between internal SNR and total SNR is important: the main factor reducing signal clarity is not internal variability, but the additional model uncertainty included in total uncertainty.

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
fig11_threshold_exceedance_probability.svg
```

---



#### Output and figure analysis for threshold exceedance probabilities

The threshold-probability output translates the warming distributions into risk-style statements. Figure 11 shows the probability that regional JJA warming exceeds 2 °C or 3 °C relative to the 1995--2014 baseline.

Near-term exceedance probabilities are low. In 2021--2040, the probability of exceeding 2 °C is about 0.8% in MED, 2.9% in NEU, and 8.4% in WCE; the probability of exceeding 3 °C is 0% in all three regions. By 2041--2060, exceedance of 2 °C becomes much more likely, especially in WCE at about 77.0% and MED at about 69.1%, while NEU reaches about 43.2%. By 2081--2100, WCE and MED exceed both 2 °C and 3 °C with probability 100%, while NEU exceeds 2 °C with probability about 94.8% and 3 °C with probability about 60.6%.

This output provides the risk interpretation of the uncertainty analysis. WCE and MED show highly robust late-century threshold exceedance. NEU has high late-century warming, but its 3 °C exceedance probability remains lower because its warming distribution is wider and includes stronger model disagreement.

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
R\in\{\mathrm{NEU},\mathrm{WCE},\mathrm{MED}\},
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

Output file:

```text
regional_temporal_comparison_summary.csv
```

Figure files:

```text
fig12_regional_temporal_internal_sd.svg
fig13_regional_temporal_total_sd.svg
fig14_regional_temporal_internal_contribution.svg
fig15_snr_threshold_probability_comparison.svg
```

---



#### Output and figure analysis for regional and temporal comparison

The regional-temporal comparison output combines warming magnitude, uncertainty size, contribution rates, SNR, and threshold probabilities in one summary table. It provides the most compact synthesis of the main results.

Figure 12 compares internal SD across regions and periods. It confirms that internal variability is higher in NEU and WCE than in MED, but it does not show a strong increasing trend over time. This supports the interpretation that internal variability is regionally relevant but not the main driver of long-term uncertainty growth.

Figure 13 compares total SD across regions and periods. Total uncertainty increases from 2021--2040 to 2081--2100 in all regions, with the strongest increase in NEU. This figure is the clearest regional-temporal summary of total projection uncertainty.

Figure 14 compares internal contribution rates. Internal contribution decreases over time in all regions. WCE has the highest near-term internal contribution, about 33.1%, but even in WCE model uncertainty is already the larger component. By the late century, internal contribution is below 10% in all regions. This figure supports the conclusion that model uncertainty becomes increasingly dominant at longer lead times.

Figure 15 links total SNR with threshold exceedance probability. It shows that high warming and high signal clarity generally correspond to stronger exceedance probabilities, especially in WCE and MED by the late century. The figure also shows why threshold probability should not be interpreted from mean warming alone: it depends on both the location and the spread of the warming distribution.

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
fig16_bootstrap_ci_uncertainty_metrics.svg
fig17_bootstrap_ci_snr_threshold_probability.svg
```



#### Output and figure analysis for bootstrap confidence intervals

The hierarchical bootstrap output adds uncertainty ranges around the derived statistics. Figure 16 shows bootstrap confidence intervals for uncertainty metrics such as internal SD, total SD, and contribution rates. Internal SD intervals are comparatively narrow, which suggests that the within-model internal variability estimates are relatively stable. Total SD and contribution-rate intervals are wider, reflecting the limited number of models and the sensitivity of between-model variance to model sampling.

Figure 17 shows bootstrap confidence intervals for SNR and threshold exceedance probabilities. The lower confidence bound for total SNR remains above 1 across the bootstrap results, which supports the conclusion that the warming signal is larger than total uncertainty in the analyzed region-period combinations. Threshold exceedance probabilities are most stable when they are near 0 or 1, such as long-term WCE and MED exceedance of 3 °C. Mid-term threshold probabilities are more uncertain because the thresholds are closer to the center of the warming distributions.

The bootstrap results therefore strengthen the main interpretation while also showing where caution is needed. The qualitative dominance of model uncertainty is clear in the central estimates, but the exact contribution rates should be interpreted carefully because the model sample contains only five models.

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
fig18_balanced_20_member_sensitivity.svg
```

If the full-member and balanced estimates are close, the report can state that the conclusions are robust to unequal ensemble sizes across models.

---



#### Output and figure analysis for balanced 20-member sensitivity

The balanced 20-member sensitivity output checks whether unequal ensemble sizes affect the main conclusions. Figure 18 compares full-member estimates with estimates based on balanced 20-member subsamples from each model. The points lie very close to the one-to-one line.

The differences are very small. The maximum absolute difference is about 0.004 °C for total SD, about 0.004 °C for internal SD, and less than 0.01 in internal contribution. This means the unequal member counts across the five models do not materially change the uncertainty estimates, SNR values, or contribution-rate conclusions.

The sensitivity analysis supports the use of equal model weighting in the main workflow. It also shows that the main conclusion is not an artifact of CESM2(CMIP6) or ACCESS-ESM1-5 having more ensemble members than CanESM5, E3SMv2, or MPI-ESM1-2-LR.

## 14. Figure Design

| Figure | Title | Main message |
|---:|---|---|
| 1 | Study region map | Shows NEU, WCE, and MED |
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



### Result-based figure analysis summary

| Figure | Result-based interpretation |
|---:|---|
| 1 | The study region map confirms that the analysis is based on NEU, WCE, and MED, enabling a north--central--south European comparison. |
| 2 | Regional JJA warming increases monotonically in all regions; WCE has the strongest late-century warming, followed by MED and NEU. |
| 3 | Model-specific forced responses diverge strongly by the late century, especially in NEU, which explains the large model-uncertainty component. |
| 4 | Internal SD is lowest in MED and higher in NEU/WCE, but it remains relatively stable over time. |
| 5 | Model SD increases strongly over time and is largest in late-century NEU. |
| 6 | Model uncertainty dominates total uncertainty in all region-period combinations, and its contribution increases toward the late century. |
| 7 | Total SD increases over time; the largest total uncertainty occurs in NEU in 2081--2100. |
| 8 | The 90% prediction ranges widen over time; NEU has the widest late-century range despite not having the highest mean warming. |
| 9 | Total SNR is above 1 in all cases but is lowest in NEU, indicating weaker signal clarity relative to total uncertainty. |
| 10 | Internal SNR is much larger than total SNR, showing that the forced signal has clearly emerged from internal variability. |
| 11 | Threshold exceedance probabilities increase sharply over time; late-century WCE and MED exceed 2 °C and 3 °C with probability 100%. |
| 12 | Internal variability is regionally different but temporally stable, with MED generally lower than NEU and WCE. |
| 13 | Total uncertainty grows with lead time and is especially high in NEU by the late century. |
| 14 | Internal contribution declines over time, confirming the increasing dominance of model uncertainty. |
| 15 | Total SNR and threshold probabilities together show how signal clarity and risk-style exceedance interpretation are connected. |
| 16 | Bootstrap intervals indicate relatively stable internal SD estimates but wider uncertainty around total SD and contribution rates. |
| 17 | Bootstrap intervals support robust signal emergence, while mid-term threshold probabilities remain more uncertain than near-zero or near-one probabilities. |
| 18 | Balanced 20-member sensitivity results are almost identical to full-member estimates, so unequal ensemble sizes do not drive the main conclusions. |


## 15. Output File Structure

| Output category | Main content | Files |
|---|---|---|
| Data processing outputs | Regional JJA temperatures, baseline means, warming anomalies | `annual_regional_jja_temperature.csv`, `baseline_regional_jja_temperature_1995_2014.csv`, `period_mean_regional_jja_warming.csv` |
| Core analysis outputs | Forced response, internal variability, model uncertainty, total uncertainty, contribution rates | `model_forced_response.csv`, `internal_variability.csv`, `model_uncertainty.csv`, `uncertainty_decomposition.csv` |
| Diagnostic and risk outputs | Prediction ranges, total SNR, internal-only SNR, threshold probabilities | `prediction_ranges.csv`, `signal_to_noise_ratios.csv`, `threshold_exceedance_probabilities.csv` |
| Robustness outputs | Bootstrap confidence intervals and balanced 20-member sensitivity analysis | `bootstrap_confidence_intervals.csv`, `balanced_20_member_sensitivity.csv` |
| Report outputs | Main report, figures, appendix tables, bibliography | `seminar_report.md`, `figures/`, `appendix_tables.xlsx`, `references.bib` |

---



### Result-based output structure analysis

The output file structure is now complete for the main workflow. The metadata files document model selection and raw data inventory; the processed files document annual regional JJA temperature, baseline values, annual anomalies, and period-mean warming; the core result files document forced response and uncertainty decomposition; the diagnostic files document prediction ranges, SNR, threshold probabilities, and the regional-temporal master summary; and the robustness files document bootstrap confidence intervals and balanced-member sensitivity analysis.

The main point to note is that `annual_regional_jja_anomalies.csv` currently combines several preprocessing outputs in one file. This is efficient for analysis, but an additional simplified annual-temperature table could make the file structure match the workflow wording more exactly. Apart from this naming issue, the output structure supports the full report.

## 16. Report Structure

The final report is organized as follows.

### Abstract

Briefly state the dataset, variable, regions, AR6-style periods, uncertainty-decomposition method, SNR diagnostics, threshold probabilities, and the main results.

### 1. Introduction

Introduce climate projection uncertainty, the importance of regional summer temperature change, the distinction between internal variability and model uncertainty, and the role of SNR and threshold probability. End this section with the three research questions.

### 2. Data and Study Regions

Describe MMLEAv2, $tas$, SSP370, the model ensemble, member counts, equal model weighting, the three IPCC AR6 regions, and the AR6-style time periods.

### 3. Methods

Explain data preprocessing, JJA averaging, area weighting, baseline calculation, warming-indicator construction, forced-response estimation, uncertainty decomposition, SNR calculation, threshold exceedance probability, and robustness assessment.

### 4. Results

Present regional warming patterns, internal variability, model uncertainty, total uncertainty, contribution rates, SNR diagnostics, threshold probabilities, bootstrap confidence intervals, and balanced 20-member sensitivity results.

### 5. Discussion

Interpret how uncertainty structure differs across regions and periods. Discuss whether internal variability is more important in the near term, whether model uncertainty becomes more prominent in the long term, and how total uncertainty affects signal clarity and threshold-related risk.

### 6. Conclusion

Summarize the main statistical and climate findings. The conclusion connects the full workflow: MMLEAv2 data, regional JJA warming indicator, uncertainty decomposition, SNR diagnostics, threshold probabilities, and robustness checks.

---



### Result-based report-structure guidance

The current results support a clear report narrative. The Results section can be organized as follows: first present the regional warming indicator and Figure 2; then present model-specific forced responses and Figure 3; then present uncertainty decomposition using Figures 4--7; then interpret the same warming distributions through prediction ranges, SNR, and threshold probabilities using Figures 8--11; finally, synthesize regional-temporal patterns and robustness using Figures 12--18. This structure follows the statistical logic of the workflow and avoids presenting figures as disconnected outputs.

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

This report uses five CMIP6/SSP370 large-ensemble models from MMLEAv2, with 166 selected ensemble members in total, to calculate regional JJA mean temperature change in the European IPCC AR6 reference regions NEU, WCE, and MED relative to the 1995--2014 recent-past baseline. It decomposes total fixed-scenario projection uncertainty into internal variability and model uncertainty, compares internal variability and total uncertainty across near-term, mid-term, and long-term periods, and evaluates signal clarity and risk using total-uncertainty SNR, internal-variability-only SNR, and threshold exceedance probabilities. Bootstrap confidence intervals and balanced 20-member sensitivity analysis are used to assess the robustness of the uncertainty estimates and derived diagnostics.



### Result-based final summary

The completed outputs show a coherent fixed-scenario uncertainty analysis. Regional JJA warming increases strongly from 2021--2040 to 2081--2100 in all three European regions. WCE has the highest late-century mean warming, while NEU has the largest late-century total uncertainty and the widest prediction range. Internal variability is regionally relevant, especially in NEU and WCE, but it remains relatively stable over time. Model uncertainty increases strongly with future lead time and dominates total uncertainty in every region-period combination. SNR diagnostics show that the warming signal is clearly larger than internal variability and remains larger than total uncertainty, although total signal clarity is weaker in NEU. Threshold exceedance probabilities translate these patterns into risk-style results: WCE and MED show robust late-century exceedance of both 2 °C and 3 °C, while NEU shows more uncertainty for the 3 °C threshold. Bootstrap and balanced-member sensitivity analyses support the robustness of the qualitative conclusions.

## References

- IPCC AR6 Working Group I, Chapter 4: Future Global Climate: Scenario-Based Projections and Near-Term Information.
- IPCC AR6 Interactive Atlas: Regional information and future time slices.

