# Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2

## 1. Project Aim

This seminar project studies uncertainty in projected regional summer temperature change. The central question is:

> For regional summer temperature change, how much of the projection uncertainty comes from internal climate variability, and how much comes from differences between climate models?

The project focuses on statistical and data-science methods for decomposing uncertainty using a multi-model large ensemble dataset.

The core decomposition is:

$$
U_{\mathrm{total}}(R,P)
=
U_{\mathrm{internal}}(R,P)
+
U_{\mathrm{model}}(R,P).
$$

Here:

- $R$ denotes a region, such as Northern Europe, Central Europe, or the Mediterranean.
- $P$ denotes a future period, such as 2041--2070 or 2071--2100.
- $U_{\mathrm{internal}}$ denotes uncertainty from internal climate variability.
- $U_{\mathrm{model}}$ denotes uncertainty from differences between climate models.

Scenario uncertainty is not the main focus. It can be included only as an optional sensitivity analysis because the selected MMLEAv2 models do not provide a fully balanced scenario design across all models.

---

## 2. Main Research Question

The main research question is:

> How do internal variability and model uncertainty contribute to uncertainty in regional summer temperature change across different European regions and future periods?

More specifically, the project asks:

1. How large is the projected summer warming signal in each selected region?
2. How large is within-model uncertainty caused by internal variability?
3. How large is between-model uncertainty caused by differences in model forced responses?
4. How do the relative contributions of these uncertainty sources vary across regions?
5. How do the relative contributions change from mid-century to late-century?

---

## 3. Uncertainty Framework

Climate projection uncertainty is commonly separated into three broad components:

| Uncertainty source | Meaning | Role in this seminar project |
|---|---|---|
| Internal variability | Natural variability of the climate system under the same external forcing | Main component |
| Model uncertainty | Differences in model structure, parameterization, and forced response | Main component |
| Scenario uncertainty | Differences caused by future emissions and forcing pathways | Not focused on |

In this project, internal variability is estimated from the spread of ensemble members within the same model. Model uncertainty is estimated from the spread of ensemble means across different climate models.

A useful statistical representation is:

$$
Y_{m,r,R,P}
=
\mu_{R,P}
+
a_{m,R,P}
+
\varepsilon_{m,r,R,P},
$$

where:

- $Y_{m,r,R,P}$ is the summer temperature change for model $m$, ensemble member $r$, region $R$, and period $P$.
- $\mu_{R,P}$ is the multi-model mean forced response for region $R$ and period $P$.
- $a_{m,R,P}$ is the model-specific deviation from the multi-model mean.
- $\varepsilon_{m,r,R,P}$ is the member-specific deviation due to internal variability.

The project estimates the variance of $a_{m,R,P}$ as model uncertainty and the variance of $\varepsilon_{m,r,R,P}$ as internal variability.

---

## 4. Dataset Choice

### 4.1 Dataset

The core dataset used in this project is:

**MMLEAv2: Multi-Model Large Ensemble Archive Version 2**

MMLEAv2 is well suited for this project because it provides:

- multiple single-model large ensembles;
- multiple ensemble members for each climate model;
- variables on a common grid;
- monthly near-surface air temperature, $tas$;
- therefore, the possibility of comparing within-model spread and between-model spread.

The main variable is:

$$
T = tas,
$$

where $tas$ is near-surface air temperature.

### 4.2 Selected Models

The main analysis uses five CMIP6 / SSP370 large ensemble models available in MMLEAv2:

| Model | Forcing pathway | Available members used in main analysis |
|---|---:|---:|
| ACCESS-ESM1-5 | historical + SSP370 | 40 |
| CanESM5 | historical + SSP370 | 25 |
| CESM2 | historical + SSP370 | 50 |
| E3SMv2 | historical + SSP370 | 21 |
| MPI-ESM1-2-LR | historical + SSP370 | 30 |

Thus, the number of members per model is:

$$
\{n_m\}_{m=1}^{5}
=
\{40,25,50,21,30\}.
$$

The total number of ensemble members is:

$$
40+25+50+21+30=156.
$$

The analysis will first estimate uncertainty within each model and then average across models with equal model weights. This avoids overweighting models with more ensemble members.

### 4.3 Member Choice

The main analysis should use:
[TODO] need to add why CESM2 only 50, CanESM5 only 25
[TODO] for others, future period need to have matching historical period
$$
\text{all available members from each selected model.}
$$

A balanced 20-member design should be used only as a sensitivity analysis, not as the primary design.

---

## 5. Variable, Regions, and Time Periods

### 5.1 Variable

The main variable is monthly near-surface air temperature:

$$
T_{m,r,y,k,g},
$$

where:

- $m$ indexes the climate model;
- $r$ indexes the ensemble member;
- $y$ indexes the year;
- $k$ indexes the month;
- $g$ indexes the grid cell.

The month index satisfies:

$$
k \in \{1,2,\ldots,12\}.
$$

Summer is defined as June--July--August (JJA):

$$
k \in \{6,7,8\}.
$$

### 5.2 Regions

The project should use three or four regions. A recommended regional set is:

1. NEU: Northern Europe;
2. WCE: West & Central Europe;
3. MED: Mediterranean;
4. EEU: Europe as a broader reference region.

The regions are defined using IPCC AR6 reference regions.

### 5.3 Baseline and Future Periods

The baseline period is:

$$
P_0 = 1981\text{--}2010.
$$

Recommended future periods are:

$$
P_1 = 2021\text{--}2050,
$$

$$
P_2 = 2041\text{--}2070,
$$

$$
P_3 = 2071\text{--}2100.
$$

---

## 6. Data Preprocessing

### 6.1 Select Data

For each selected model and ensemble member:

1. read monthly $tas$;
2. select the SSP370 pathway for future projections;
3. select historical data for the baseline period;
4. select JJA months;
5. select grid cells inside region $R$.

### 6.2 Unit Handling

If temperature is stored in Kelvin, it can be converted to degrees Celsius using:

$$
T(^\circ\mathrm{C}) = T(\mathrm{K}) - 273.15.
$$

For temperature changes, the numerical difference is the same in Kelvin and degrees Celsius:

$$
\Delta T(^\circ\mathrm{C}) = \Delta T(\mathrm{K}).
$$

### 6.3 Area Weights

For a grid cell $g$ with latitude $\phi_g$, define the area weight as:

$$
w_g
=
\frac{\cos(\phi_g)}{\sum_{h\in R}\cos(\phi_h)}.
$$

The weights satisfy:

$$
\sum_{g\in R} w_g = 1.
$$

The weights are used here because grid cells at higher latitudes represent smaller physical areas than grid cells near the equator.

---

## 7. Summer Temperature Indicator

### 7.1 Annual Regional JJA Mean Temperature

For model $m$, ensemble member $r$, year $y$, and region $R$, define the annual regional summer mean temperature as:

$$
I_{m,r,y,R}
=
\sum_{g\in R} w_g
\left(
\frac{1}{3}\sum_{k\in\{6,7,8\}} T_{m,r,y,k,g}
\right).
$$

This indicator first averages over June, July, and August, and then computes the area-weighted regional mean.

### 7.2 Period Mean Summer Temperature

For a period $P$, define the period mean summer temperature as:

$$
I_{m,r,P,R}
=
\frac{1}{|P|}\sum_{y\in P} I_{m,r,y,R}.
$$

Here, $|P|$ is the number of years in period $P$.

---

## 8. Temperature Change Relative to Baseline

### 8.1 Baseline Mean

For the baseline period $P_0=1981\text{--}2010$, compute:

$$
I_{m,r,P_0,R}
=
\frac{1}{|P_0|}\sum_{y\in P_0} I_{m,r,y,R}.
$$

### 8.2 Future Warming Signal

For a future period $P$, define the summer temperature change relative to the baseline as:

$$
\Delta I_{m,r,P,R}
=
I_{m,r,P,R}
-
I_{m,r,P_0,R}.
$$

For simpler notation, define:

$$
Y_{m,r,R,P}
=
\Delta I_{m,r,P,R}.
$$

The object $Y_{m,r,R,P}$ is the core data matrix of the project. It contains one regional summer temperature change value for each model, ensemble member, region, and future period.

---

## 9. Forced Response Estimation

Large ensembles are useful because the ensemble mean of a single model can be interpreted as an estimate of that model's forced response. The spread around the ensemble mean represents internal variability.

### 9.1 Model-Specific Forced Response

For each model $m$, define the ensemble mean warming as:

$$
\overline{Y}_{m,R,P}
=
\frac{1}{n_m}\sum_{r=1}^{n_m}Y_{m,r,R,P}.
$$

Here:

- $n_m$ is the number of ensemble members in model $m$;
- $\overline{Y}_{m,R,P}$ is the model-specific forced warming signal.

### 9.2 Multi-Model Forced Response

The equally weighted multi-model mean forced response is:

$$
\overline{Y}_{\cdot,R,P}
=
\frac{1}{M}\sum_{m=1}^{M}\overline{Y}_{m,R,P},
$$

where $M=5$ is the number of selected models.

---

## 10. Internal Variability / Aleatoric Uncertainty

Internal variability is estimated from the spread of ensemble members within the same model.

### 10.1 Within-Model Internal Variance

For each model $m$, region $R$, and future period $P$, compute:

$$
s^2_{\mathrm{internal},m,R,P}
=
\frac{1}{n_m-1}
\sum_{r=1}^{n_m}
\left(
Y_{m,r,R,P}
-
\overline{Y}_{m,R,P}
\right)^2.
$$

This quantity measures the uncertainty caused by different initial conditions within the same model and forcing pathway.

### 10.2 Equal-Model-Weight Internal Uncertainty

To avoid overweighting models with more members, compute internal uncertainty by averaging model-level variances equally across models:

$$
U_{\mathrm{internal},R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}
 s^2_{\mathrm{internal},m,R,P}.
$$

The corresponding standard deviation is:

$$
\sigma_{\mathrm{internal},R,P}
=
\sqrt{U_{\mathrm{internal},R,P}}.
$$

---

## 11. Model Uncertainty / Structural Uncertainty

Model uncertainty is estimated from differences between model-specific ensemble mean warming signals.

### 11.1 Between-Model Variance

For each region $R$ and future period $P$, compute:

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

The corresponding standard deviation is:

$$
\sigma_{\mathrm{model},R,P}
=
\sqrt{U_{\mathrm{model},R,P}}.
$$

This quantity answers the question:

> How much do projected regional summer warming signals differ across climate models?

### 11.2 Optional Finite-Ensemble Correction

Because each model mean $\overline{Y}_{m,R,P}$ is estimated from a finite number of ensemble members, it contains sampling uncertainty. A corrected version of model uncertainty can be computed as:

$$
U_{\mathrm{model,adj},R,P}
=
\max\left\{
0,
U_{\mathrm{model},R,P}
-
\frac{1}{M}\sum_{m=1}^{M}
\frac{s^2_{\mathrm{internal},m,R,P}}{n_m}
\right\}.
$$

For a master-level seminar project, the unadjusted version can be used as the main result, while the adjusted version can be reported as a robustness check.

---

## 12. Total Uncertainty and Contribution Ratios

### 12.1 Total Uncertainty

The total uncertainty is defined as the sum of internal variability and model uncertainty:

$$
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
$$

### 12.2 Contribution of Internal Variability

The fractional contribution of internal variability is:

$$
C_{\mathrm{internal},R,P}
=
\frac{U_{\mathrm{internal},R,P}}{U_{\mathrm{total},R,P}}.
$$

### 12.3 Contribution of Model Uncertainty

The fractional contribution of model uncertainty is:

$$
C_{\mathrm{model},R,P}
=
\frac{U_{\mathrm{model},R,P}}{U_{\mathrm{total},R,P}}.
$$

The two contributions sum to one:

$$
C_{\mathrm{internal},R,P}
+
C_{\mathrm{model},R,P}
=1.
$$

In percentage form, report:

$$
100\times C_{\mathrm{internal},R,P}
$$

and

$$
100\times C_{\mathrm{model},R,P}.
$$

These contribution ratios are the central results of the seminar project.

---

## 13. Cross-Region and Cross-Time Comparison

The data-science part of the project is the comparison of uncertainty structures across regions and future periods.

### 13.1 Regional Comparison

For each region $R$, compare:

$$
U_{\mathrm{internal},R,P},
\qquad
U_{\mathrm{model},R,P},
\qquad
C_{\mathrm{internal},R,P},
\qquad
C_{\mathrm{model},R,P}.
$$

The analysis should answer:

1. Which region has the largest total uncertainty?
2. Which region has the largest internal variability?
3. Which region has the largest model uncertainty?
4. Does the Mediterranean have a different uncertainty structure from Northern Europe or Central Europe?

### 13.2 Time-Period Comparison

For each future period $P$, compare:

$$
P_1=2021\text{--}2050,
\qquad
P_2=2041\text{--}2070,
\qquad
P_3=2071\text{--}2100.
$$

The analysis should examine whether:

- $U_{\mathrm{model},R,P}$ increases with projection horizon;
- $C_{\mathrm{internal},R,P}$ is larger in the near term;
- $C_{\mathrm{model},R,P}$ becomes larger in the late century.

These should be treated as empirical questions, not assumptions.

---

## 14. Bootstrap Uncertainty of the Estimated Uncertainty Components

Because the project has a statistical and data-science focus, bootstrap confidence intervals should be added to the uncertainty estimates.

### 14.1 Hierarchical Bootstrap Design

Use a hierarchical bootstrap with two levels.

#### Level 1: Resample Models

For bootstrap repetition $b$, sample $M$ models with replacement from the selected model set:

$$
m_1^{*(b)},m_2^{*(b)},\ldots,m_M^{*(b)}.
$$

#### Level 2: Resample Members Within Each Model

For each selected bootstrap model $m_j^{*(b)}$, resample ensemble members with replacement:

$$
r_1^{*(b)},r_2^{*(b)},\ldots,r_{n_{m_j}}^{*(b)}.
$$

#### Level 3: Recompute Uncertainty Components

For each bootstrap sample, recompute:

$$
U_{\mathrm{internal},R,P}^{*(b)},
$$

$$
U_{\mathrm{model},R,P}^{*(b)},
$$

$$
C_{\mathrm{internal},R,P}^{*(b)},
$$

$$
C_{\mathrm{model},R,P}^{*(b)}.
$$

Repeat this procedure for:

$$
b=1,2,\ldots,B,
$$

with a recommended value of:

$$
B=1000.
$$

### 14.2 Bootstrap Confidence Intervals

For any estimated quantity $Q$, such as $C_{\mathrm{model},R,P}$, the percentile bootstrap confidence interval is:

$$
\mathrm{CI}_{95\%}(Q)
=
\left[
Q_{2.5\%}^{*},
Q_{97.5\%}^{*}
\right].
$$

This allows the project to discuss whether a conclusion, such as model uncertainty being larger than internal variability in a region, is statistically stable.

---

## 15. Sensitivity Analysis 1: Balanced 20-Member Design

The main analysis uses all available members:

$$
n_m \in \{40,25,100,21,30\}.
$$

However, because the ensemble sizes are unequal, a balanced sensitivity analysis should be performed.

### 15.1 Balanced Subsampling

For each model $m$, randomly select 20 members:

$$
n_m^{\mathrm{balanced}}=20.
$$

Then recompute:

$$
U_{\mathrm{internal},R,P}^{20},
$$

$$
U_{\mathrm{model},R,P}^{20},
$$

$$
C_{\mathrm{internal},R,P}^{20},
$$

$$
C_{\mathrm{model},R,P}^{20}.
$$

Repeat the random 20-member subsampling several times, for example:

$$
B_{20}=100.
$$

### 15.2 Compare Full-Member and Balanced Results

Compare the full-member result with the balanced 20-member result:

$$
\Delta C_{\mathrm{internal}}
=
C_{\mathrm{internal}}^{\mathrm{full}}
-
C_{\mathrm{internal}}^{20},
$$

$$
\Delta C_{\mathrm{model}}
=
C_{\mathrm{model}}^{\mathrm{full}}
-
C_{\mathrm{model}}^{20}.
$$

If the differences are small, the conclusion is robust to unequal ensemble sizes. If the differences are large, the results are sensitive to the ensemble-size structure.

---

## 16. Optional Extension: Limited Scenario Sensitivity Analysis

Scenario uncertainty should not be the main focus of the project because MMLEAv2 does not provide a fully balanced scenario design across all selected models. However, a limited SSP370--SSP585 comparison can be included as an optional extension.

### 16.1 Possible Scenario Subset

Use only models that provide both SSP370 and SSP585. A possible subset is:

| Model | Members |
|---|---:|
| ACCESS-ESM1-5 | 40 |
| CanESM5 | 25 |
| MPI-GE CMIP6 | 30 |
| UKESM1-0-LL | 13 |

Additional models with smaller ensembles, such as MIROC-ES2L or IPSL-CM6A-LR, may be included cautiously.

### 16.2 Add a Scenario Dimension

Let:

$$
s \in \{\mathrm{SSP370},\mathrm{SSP585}\}.
$$

The temperature change data now become:

$$
Y_{m,s,r,R,P}.
$$

For each model and scenario, compute:

$$
\overline{Y}_{m,s,R,P}
=
\frac{1}{n_{m,s}}\sum_{r=1}^{n_{m,s}}Y_{m,s,r,R,P}.
$$

The scenario-specific multi-model mean is:

$$
\overline{Y}_{\cdot,s,R,P}
=
\frac{1}{M_s}\sum_{m=1}^{M_s}\overline{Y}_{m,s,R,P},
$$

where $M_s$ is the number of models available for scenario $s$.

The mean across scenarios is:

$$
\overline{Y}_{\cdot,\cdot,R,P}
=
\frac{1}{S}\sum_{s=1}^{S}\overline{Y}_{\cdot,s,R,P},
$$

where $S=2$.

A simple scenario uncertainty estimate is:

$$
U_{\mathrm{scenario},R,P}
=
\frac{1}{S-1}
\sum_{s=1}^{S}
\left(
\overline{Y}_{\cdot,s,R,P}
-
\overline{Y}_{\cdot,\cdot,R,P}
\right)^2.
$$

This result should be described as a limited scenario sensitivity analysis, not as a full scenario uncertainty decomposition.

---

## 17. Optional Observation Check

An optional observation check can be used to evaluate whether the historical model behavior is broadly reasonable.

Possible observational or reanalysis datasets include:

- BEST $tas$;
- GISTEMP $tas$;
- HadCRUT5 $tas$;
- ERA5, especially if analyzing extremes such as $TXx$.

For observations, compute the same regional summer indicator:

$$
I_{y,R}^{\mathrm{obs}}
=
\sum_{g\in R} w_g
\left(
\frac{1}{3}\sum_{k\in\{6,7,8\}} T_{y,k,g}^{\mathrm{obs}}
\right).
$$

Then compute the observed anomaly relative to the same baseline period:

$$
\Delta I_{y,R}^{\mathrm{obs}}
=
I_{y,R}^{\mathrm{obs}}
-
I_{P_0,R}^{\mathrm{obs}}.
$$

This check is not part of the main uncertainty decomposition. It is mainly useful for contextualizing model behavior during the historical period.

---

## 18. Required Figures

The seminar project should aim to produce at least six figures.

### Figure 1: Map of Study Regions

Show the selected regions, such as Northern Europe, Central Europe, the Mediterranean, and Europe as a broader reference region.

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

### Figure 5: Time Evolution of Uncertainty

Show how uncertainty changes across:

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
C_{\mathrm{model},R,P}.
$$

Purpose:

> Evaluate whether the dominant source of uncertainty changes with projection horizon.

### Figure 6: Full-Member vs Balanced 20-Member Sensitivity

Compare:

$$
C_{\mathrm{model}}^{\mathrm{full}}
$$

with:

$$
C_{\mathrm{model}}^{20}.
$$

This can be shown with a scatter plot or paired bar chart.

Purpose:

> Check whether the main conclusions depend on unequal ensemble sizes.

---

## 19. Recommended Tables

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

### Table 4: Bootstrap Confidence Intervals

For each region and period, report confidence intervals for:

$$
C_{\mathrm{internal},R,P}
$$

and:

$$
C_{\mathrm{model},R,P}.
$$

### Table 5: Sensitivity Analysis Results

Compare the full-member design and the balanced 20-member design.

---

## 20. Expected Interpretation of Results

The final seminar paper should avoid claiming specific numerical conclusions before the analysis is completed. However, the interpretation can be structured around the following expected discussion points.

### 20.1 Suitability of MMLEAv2

MMLEAv2 is suitable because it provides a multi-model large ensemble structure. This allows the project to estimate both:

$$
U_{\mathrm{internal}}
$$

and:

$$
U_{\mathrm{model}}.
$$

### 20.2 Regional Dependence of Uncertainty Sources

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

### 20.3 Time Dependence of Uncertainty Sources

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

### 20.4 Main Design and Robustness

The main analysis uses all available ensemble members from the five selected models. To avoid overweighting large ensembles, uncertainty components are estimated hierarchically and averaged with equal model weights.

The balanced 20-member design is used only as a robustness check.

### 20.5 Scenario Uncertainty

Scenario uncertainty is not the main research focus because the model-scenario-member structure is not fully balanced across all selected MMLEAv2 models. A limited SSP370--SSP585 comparison can be included as an optional sensitivity analysis.

---

## 21. Complete Workflow Summary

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

15. Compare regions and periods.
16. Add hierarchical bootstrap confidence intervals.
17. Perform balanced 20-member sensitivity analysis.
18. Optionally perform limited SSP370--SSP585 scenario sensitivity analysis.
19. Optionally compare historical anomalies with observational datasets.
20. Write the final seminar report around the regional and temporal structure of uncertainty sources.

### 21.1 Required Intermediate Result Files For Each Script Step

To make every pipeline step inspectable and reproducible, each script should write at least one intermediate artifact.

| Step | Script | Main output | Intermediate output(s) for step checking |
|---|---|---|---|
| 1 | scripts/01_make_manifest.py | metadata/data_manifest.csv | metadata/unmatched_files.csv |
| 2 | scripts/02_compute_indicators.py | data/processed/indicators.csv; data/processed/model_forced_response.csv; data/processed/multimodel_forced_response.csv | data/interim/regional_jja_annual.csv; data/interim/region_grid_cells.csv; data/interim/regional_period_tas.csv; tables/indicator_validation.csv |
| 3 | scripts/03_compute_uncertainty.py | tables/uncertainty_components.csv | data/interim/model_period_stats.csv; tables/uncertainty_validation.csv |
| 4 | scripts/04_bootstrap.py | tables/bootstrap_ci.csv | data/interim/bootstrap_replicates.csv; tables/balanced20_sensitivity.csv; tables/bootstrap_validation.csv |
| 5 | scripts/05_plot_figures.py | figures/*.png | tables/figure_index.csv |
| 6 | scripts/06_render_report.py | report/report.pdf; report/report.docx | tables/report_render_log.csv |

This stepwise output design ensures that if a downstream step fails, you can inspect upstream intermediate files directly and diagnose the exact issue without rerunning the full workflow.

---

## 22. Recommended Final Design

| Item | Recommended choice |
|---|---|
| Dataset | MMLEAv2 |
| Main variable | $tas$ |
| Indicator | Regional JJA mean temperature change |
| Baseline | 1981--2010 |
| Future periods | 2041--2070 and 2071--2100 |
| Main models | ACCESS-ESM1-5, CanESM5, CESM2, E3SMv2, MPI-GE CMIP6 |
| Ensemble members | All available members |
| Main pathway | SSP370 |
| Main uncertainty sources | Internal variability and model uncertainty |
| Scenario uncertainty | Optional sensitivity analysis only |
| Main method | Hierarchical variance decomposition |
| Statistical robustness | Hierarchical bootstrap |
| Ensemble-size robustness | Balanced 20-member subsampling |

A concise description of the final seminar project is:

> This project uses all available members from five CMIP6/SSP370 large ensemble models in MMLEAv2 to estimate regional JJA mean temperature change relative to 1981--2010. It decomposes projection uncertainty into internal variability and model uncertainty using a hierarchical variance decomposition, compares the resulting uncertainty structure across regions and future periods, and evaluates robustness using bootstrap confidence intervals and a balanced 20-member sensitivity analysis.
