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

- $R$ denotes a region.
- $P$ denotes a future period.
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

The analysis uses:

For CESM2, only 50 members of original CMIP6 biomass burning forcing.
For CanESM5, only one set of 25 members (p1) with the same remapping method
For other models, all members that both historical data and future data are available.

---

## 5. Variable, Regions, and Time Periods

### 5.1 Variable

The variable is monthly near-surface air temperature:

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

The project use four regions:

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

Three future periods are:

$$
P_1 = 2011\text{--}2040,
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

As temperature is stored in Kelvin, it can be converted to degrees Celsius using:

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

## 10. Internal Variability 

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

## 11. Model Uncertainty 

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

## 13. Signal-to-Noise Ratio Diagnostic

Signal-to-Noise (SNR) is calculated to assess whether the projected regional summer warming signal is large enough to be distinguished from internal climate variability.

### 13.1 Signal Definition

For each region $R$ and future period $P$, define the projected warming signal as the equally weighted multi-model mean forced response:

$$
S_{R,P}
=
\overline{Y}_{\cdot,R,P}
=
\frac{1}{M}\sum_{m=1}^{M}\overline{Y}_{m,R,P}.
$$

Then use the absolute signal magnitude so that the formula is always positive, valid for any region, period, or variable:

$$
|S_{R,P}|.
$$

### 13.2 Internal-Variability SNR

The main SNR diagnostic compares the forced warming signal with internal climate variability:

$$
\mathrm{SNR}_{\mathrm{internal},R,P}
=
\frac{|S_{R,P}|}{\sigma_{\mathrm{internal},R,P}}
=
\frac{|\overline{Y}_{\cdot,R,P}|}
{\sqrt{U_{\mathrm{internal},R,P}}}.
$$

It answers the question:

> Is the projected regional summer warming signal large relative to the background internal variability?

Interpretation:

| Value | Interpretation |
|---:|---|
| $\mathrm{SNR}_{\mathrm{internal}} < 1$ | The warming signal is smaller than the estimated internal variability. |
| $\mathrm{SNR}_{\mathrm{internal}} \approx 1$ | The warming signal is comparable to internal variability. |
| $\mathrm{SNR}_{\mathrm{internal}} > 1$ | The warming signal is larger than internal variability. |
| $\mathrm{SNR}_{\mathrm{internal}} > 2$ | The warming signal is clearly separated from internal variability. |

This diagnostic complements the variance decomposition. The contribution ratios show where uncertainty comes from, while the SNR shows whether the warming signal is large relative to internal noise.

### 13.3 Total-Uncertainty SNR

The total fixed-scenario SNR:

$$
\mathrm{SNR}_{\mathrm{total},R,P}
=
\frac{|S_{R,P}|}{\sigma_{\mathrm{total},R,P}}
=
\frac{|\overline{Y}_{\cdot,R,P}|}
{\sqrt{U_{\mathrm{total},R,P}}}.
$$

This answers a different question:

> Is the projected warming signal large relative to the combined internal and model uncertainty under the fixed SSP370 pathway?

### 13.4 Model-Specific SNR

The model-specific SNR will be computed as:

$$
\mathrm{SNR}_{\mathrm{internal},m,R,P}
=
\frac{|\overline{Y}_{m,R,P}|}{s_{\mathrm{internal},m,R,P}}.
$$

This quantity is useful for checking whether one model has an unusually weak forced signal or unusually large internal variability. 

---

## 14. Cross-Region and Cross-Time Comparison

The data-science part of the project is the comparison of uncertainty structures across regions and future periods.

### 14.1 Regional Comparison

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

The analysis answers:

1. Which region has the largest total uncertainty?
2. Which region has the largest internal variability?
3. Which region has the largest model uncertainty?
4. Does the Mediterranean have a different uncertainty structure from Northern Europe or Central Europe?

### 14.2 Time-Period Comparison

For each future period $P$, compare:

$$
P_1=2011\text{--}2040,
\qquad
P_2=2041\text{--}2070,
\qquad
P_3=2071\text{--}2100.
$$

The analysis wants to check whether:

- $U_{\mathrm{model},R,P}$ increases with projection horizon;
- $C_{\mathrm{internal},R,P}$ is larger in the near term;
- $C_{\mathrm{model},R,P}$ becomes larger in the late century.


