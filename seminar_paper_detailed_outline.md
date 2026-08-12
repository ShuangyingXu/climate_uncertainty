# Statistical Decomposition and Interpretation of Uncertainty in Regional Summer Temperature Change Using MMLEAv2

## Alternative Title

# Uncertainty in Projected Regional Summer Temperature Change: A Multi-Model Large-Ensemble Analysis

---

# Abstract

## Content to Include

- Briefly explain that regional climate projections should not be represented only by a single mean warming value. Projection spread and uncertainty sources also need to be described.
- Define the study target:
  - regional JJA mean temperature change;
  - NEU, WCE, and MED;
  - relative to 1995–2014;
  - under SSP370.
- Introduce the data:
  - MMLEAv2;
  - five CMIP6 large-ensemble models;
  - 166 ensemble members.
- Summarize the methods:
  - within-model member spread to estimate internal variability;
  - spread among model ensemble means to estimate model uncertainty;
  - equal model weighting;
  - prediction ranges;
  - internal and total signal-to-noise ratios;
  - exceedance probabilities for \(2^\circ\mathrm{C}\) and \(3^\circ\mathrm{C}\);
  - hierarchical bootstrap;
  - balanced 20-member sensitivity analysis.
- Summarize the main results:
  - all regions warm substantially with increasing projection lead time;
  - WCE has the highest late-century mean warming;
  - internal variability differs across regions but remains relatively stable across periods;
  - model uncertainty increases over time and dominates late-century total uncertainty;
  - NEU does not have the highest mean warming but has the largest total uncertainty and widest prediction range;
  - the warming signal is very clear relative to internal variability, but model disagreement reduces total signal clarity.
- Conclude that uncertainty contributions depend on the temporal scale of the prediction target.
- Note that for 20-year mean warming, temporal averaging smooths much of the interannual internal variability.

## Avoid in the Abstract

- Do not include equations.
- Do not list all five models in detail.
- Do not provide a full literature review.
- Do not report every numerical result.
- Do not devote substantial space to limitations or extensions.

---

# 1. Introduction

## 1.1 Background and Motivation: Uncertainty in Regional Climate Projections

### Purpose

Explain why regional climate projections should be understood as distributions and why reporting only the multi-model mean is insufficient.

### Content to Include

- Climate projections are not single deterministic values of the future climate.
- For the same region and future period:
  - different ensemble members produce different climate trajectories;
  - different climate models produce different forced responses.
- A climate projection is therefore better represented as a distribution that includes:
  - a central estimate;
  - uncertainty spread;
  - a plausible range;
  - the probability of exceeding a specified threshold.
- Explain the practical relevance of regional JJA temperature:
  - heat exposure;
  - public health;
  - agriculture;
  - ecosystems;
  - energy demand;
  - adaptation planning.
- Explain the characteristics of regional projections:
  - regional warming patterns are spatially heterogeneous;
  - internal climate variability is often more visible at regional scales;
  - natural variability may temporarily amplify or weaken the forced warming signal.
- Explain the limitations of reporting only the multi-model mean:
  - it does not show differences among members within the same model;
  - it does not show disagreement among model forced responses;
  - it does not show how wide the projection range is;
  - it does not show whether the warming signal is large relative to uncertainty;
  - it does not directly provide threshold-related probabilities.
- Introduce the main questions:
  - How much warming is projected?
  - How uncertain is the projection?
  - Which sources contribute to that uncertainty?
  - How can the uncertainty be interpreted?
- End with a transition to a framework connecting general statistical uncertainty with the structure of climate-model ensembles.

### Suggested Literature

- Hawkins and Sutton;
- IPCC AR6;
- probabilistic climate-projection literature.

### Avoid in This Section

- Do not introduce detailed model and member counts.
- Do not present variance-decomposition equations.
- Do not report empirical results.
- Do not emphasize a journal-style research gap.
- Do not discuss the effect of 20-year averaging on internal variability in detail.

---

## 1.2 Conceptual and Literature Framework

### Purpose

Introduce in one coherent framework:

- aleatoric and epistemic uncertainty;
- internal, model, and scenario uncertainty;
- the conceptual relationship between statistical and climate-specific uncertainty;
- the hierarchical multi-model large-ensemble structure;
- the fixed-scenario framework;
- distribution-based interpretation.

---

### 1.2.1 Statistical Concepts of Uncertainty

#### Aleatoric Uncertainty

- Represents stochastic variation inherent in the system.
- It may remain even if the model structure and parameters are fully known.
- It is commonly represented through:
  - repeated outcomes;
  - conditional variance;
  - probability distributions;
  - prediction spread.

#### Epistemic Uncertainty

- Arises from incomplete knowledge or imperfect model representation.
- It may include:
  - model structure;
  - parameters;
  - omitted processes;
  - limited data;
  - simplified assumptions.
- In principle, it may be reduced through improved theory, data, and models.

#### Important Qualification

- The aleatoric–epistemic distinction is a useful interpretive framework.
- In complex climate models:
  - the two categories are not always fully independent;
  - they cannot always be separated cleanly;
  - they are not necessarily additive in a simple way.

#### Common Statistical Representations

- variance;
- standard deviation;
- prediction intervals;
- ensemble spread;
- probability;
- signal-to-noise ratio.

---

### 1.2.2 Climate-Specific Uncertainty and Its Statistical Interpretation

#### Internal Variability

- Refers to natural climate fluctuations under the same model structure and external forcing.
- Different initial conditions produce different climate trajectories.
- In a large ensemble, it is represented by the spread among members of the same model.
- It has an **aleatoric-like interpretation**:
  - it describes variability that remains under a fixed model and forcing;
  - it should not be treated as exactly equivalent to all forms of statistical aleatoric uncertainty.

#### Model Uncertainty

- Refers to differences in simulated forced climate responses across climate models.
- It may arise from:
  - model structure;
  - parameterizations;
  - climate feedbacks;
  - representations of physical processes.
- In a multi-model large ensemble, it is represented by the spread among model-specific ensemble means.
- It has an **epistemic-like interpretation**:
  - it reflects differences in model structure and scientific representation;
  - the spread among the selected five models does not represent all real-world epistemic uncertainty.

#### Scenario Uncertainty

- Arises from differences among future forcing pathways.
- It is related to future emissions, land use, and socioeconomic development.
- This study fixes SSP370 and therefore does not estimate scenario uncertainty.
- It is best interpreted as conditional pathway uncertainty rather than within-model randomness.

#### Conceptual Summary Table

| Climate uncertainty source | Statistical interpretation | Role in this paper |
|---|---|---|
| Internal variability | Aleatoric-like variability | Estimated from within-model member spread |
| Model uncertainty | Epistemic-like model disagreement | Estimated from model ensemble-mean spread |
| Scenario uncertainty | Conditional pathway uncertainty | Fixed under SSP370 |

#### Key Clarification

- The mapping between climate-specific and statistical uncertainty is interpretive rather than exact.
- Internal variability and model uncertainty are the two components analyzed in the current decomposition.
- Scenario uncertainty is excluded from the fixed-scenario analysis.

---

### 1.2.3 Hierarchical Large-Ensemble Framework

Introduce the conceptual representation:

\[
Y_{m,r,R,P}
=
\mu_{R,P}
+
a_{m,R,P}
+
\varepsilon_{m,r,R,P}.
\]

where:

- \(Y_{m,r,R,P}\) is regional JJA mean warming for model \(m\), member \(r\), region \(R\), and period \(P\);
- \(\mu_{R,P}\) is the multi-model mean forced response;
- \(a_{m,R,P}\) is the model-specific deviation from the multi-model mean;
- \(\varepsilon_{m,r,R,P}\) is the member-specific deviation associated with internal variability.

Explain that:

- within-model member variation corresponds to internal variability;
- between-model variation among ensemble means corresponds to model uncertainty;
- detailed estimators are introduced later in the Methods section.

#### Role of Large Ensembles

- A single-model large ensemble:
  - uses the same model and forcing;
  - varies initial conditions;
  - uses member spread to estimate internal variability;
  - uses the ensemble mean to estimate the model-specific forced response.
- A multi-model large ensemble:
  - includes multiple models and multiple members per model;
  - allows within-model and between-model variation to be separated.
- A single realization may mix internal variability with model-response differences.
- Large ensembles reduce this ambiguity.

#### Equal Model Weighting

- The models have unequal ensemble sizes.
- If all members were pooled with equal weight, models with more members would have more influence.
- Multi-model quantities should therefore be calculated at the model level and combined using equal model weights.

---

### 1.2.4 Fixed-Scenario and Distributional Interpretation

#### Fixed-Scenario Framework

The forcing pathway is fixed as:

\[
s=\mathrm{SSP370}.
\]

The total uncertainty analyzed in the paper is:

\[
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
\]

Use the term:

> total fixed-scenario projection uncertainty.

Do not describe this quantity as complete climate projection uncertainty across all possible scenarios.

#### From Decomposition to Interpretation

- Variance decomposition answers:
  - How large is the uncertainty?
  - Where does the uncertainty come from?
- Prediction ranges answer:
  - How wide is the projected warming distribution?
- Signal-to-noise ratios answer:
  - How large is the warming signal relative to internal or total uncertainty?
- Threshold exceedance probabilities answer:
  - What proportion of the warming distribution exceeds a specified threshold?
- These diagnostics provide complementary interpretations of the same warming distribution.

### Avoid in This Section

- Do not report contribution percentages.
- Do not discuss which region has the largest uncertainty.
- Do not provide every estimator in full detail.
- Do not present the framework as a newly invented method.

---

## 1.3 Study Aim and Research Questions

### Purpose

State the seminar work’s aim, scope, research questions, and analytical approach in a concise and neutral way.

---

### 1.3.1 Study Aim

Suggested wording:

> This seminar work aims to quantify, decompose, and interpret fixed-scenario uncertainty in projected regional JJA mean temperature change across selected European IPCC AR6 reference regions.

The analysis includes:

- calculation of regional summer warming magnitude;
- decomposition of fixed-scenario uncertainty into:
  - internal variability;
  - model uncertainty;
- interpretation of the warming distribution using:
  - prediction ranges;
  - signal-to-noise ratios;
  - threshold exceedance probabilities;
- robustness checks for the main findings.

Use neutral wording such as:

> The study applies established uncertainty-decomposition and large-ensemble methods to a regional summer-temperature analysis.

Avoid wording such as:

- fills an important gap;
- introduces a novel framework;
- makes an original theoretical contribution.

---

### 1.3.2 Study Scope

- Dataset:
  - MMLEAv2.
- Variable:
  - monthly near-surface air temperature;
  - `tas`.
- Scenario:
  - SSP370.
- Models:
  - five CMIP6 large-ensemble models.
- Total members:
  - 166.
- Regions:
  - NEU;
  - WCE;
  - MED.
- Baseline:
  - 1995–2014.
- Future periods:
  - 2021–2040;
  - 2041–2060;
  - 2081–2100.
- Indicator:
  - regional JJA mean warming;
  - calculated as 20-year period means.
- Uncertainty components:
  - internal variability;
  - model uncertainty.
- Distributional diagnostics:
  - prediction ranges;
  - internal and total signal-to-noise ratios;
  - exceedance probabilities for \(2^\circ\mathrm{C}\) and \(3^\circ\mathrm{C}\).

---

### 1.3.3 Research Questions

#### RQ1: Warming Magnitude

> How much does regional JJA mean temperature increase relative to the 1995–2014 baseline across the selected regions and future periods?

Main quantities:

- multi-model mean warming;
- regional differences;
- temporal development;
- model-specific forced responses.

#### RQ2: Uncertainty Magnitude and Source

> How large are internal variability, model uncertainty, and total fixed-scenario uncertainty, and how do their relative contributions vary across regions and periods?

Main quantities:

- internal variance and standard deviation;
- model variance and standard deviation;
- total variance and standard deviation;
- contribution rates.

#### RQ3: Interpretation of Projection Uncertainty

> How can the projected warming distribution be interpreted through prediction ranges, signal-to-noise ratios, and threshold exceedance probabilities?

Main quantities:

- absolute projection spread;
- emergence from internal variability;
- signal clarity after including model uncertainty;
- threshold-related probability statements.

---

### 1.3.4 Analytical Approach

- Convert monthly gridded `tas` into regional annual JJA temperature.
- Calculate future-period warming relative to the 1995–2014 baseline.
- Estimate model-specific forced responses from ensemble means.
- Decompose uncertainty into within-model and between-model components.
- Apply equal model weighting.
- Use the same model-member warming distribution to calculate:
  - prediction ranges;
  - signal-to-noise ratios;
  - threshold exceedance probabilities.
- Assess robustness using:
  - hierarchical bootstrap;
  - balanced 20-member subsampling.

Suggested wording:

> The analysis combines established large-ensemble uncertainty decomposition and distributional diagnostics in one consistent workflow.

---

# 2. Data and Study Design

## 2.1 MMLEAv2 Dataset and Climate Variable

### Content to Include

- Full dataset name:
  - Multi-Model Large Ensemble Archive Version 2.
- Variable:
  - monthly near-surface air temperature;
  - `tas`.
- Historical simulation:
  - used to establish the baseline.
- SSP370 simulation:
  - used for future periods.
- Original data hierarchy:
  - model;
  - ensemble member;
  - year;
  - month;
  - grid cell.
- Explain why MMLEAv2 is appropriate:
  - multiple members estimate within-model spread;
  - multiple models estimate between-model spread.
- Clarify that the inference applies to the selected model ensemble.

---

## 2.2 Model and Ensemble-Member Selection

### Models and Members

| Model | Members used |
|---|---:|
| ACCESS-ESM1-5 | 40 |
| CanESM5 | 25 |
| CESM2(CMIP6) | 50 |
| E3SMv2 | 21 |
| MPI-ESM1-2-LR | 30 |

\[
M=5,
\qquad
N=166.
\]

### Selection Rules

- CESM2:
  - use 50 members with the original CMIP6 biomass-burning forcing.
- CanESM5:
  - use p1 members with the same remapping method;
  - 25 members in total.
- Other models:
  - use available members with both the required historical and SSP370 data.

### Equal Model Weighting

- Ensemble sizes differ among models.
- Do not pool all 166 members with equal weight across models.
- Each model receives total weight:

\[
w_m=\frac{1}{M}.
\]

### Qualification

- Equal weighting does not imply that all models are equally accurate.
- It only ensures that each model has the same total influence on multi-model statistics.

---

## 2.3 Study Regions and Time Periods

### Study Regions

- NEU: Northern Europe;
- WCE: Western and Central Europe;
- MED: Mediterranean.

Explain that the three regions provide a north–central–south European comparison and allow the spatial structure of warming and uncertainty to be examined.

Insert:

- **Figure 1. Study Region Map**

### Time Periods

Baseline:

\[
P_0=1995\text{--}2014.
\]

Future periods:

\[
P_1=2021\text{--}2040,
\]

\[
P_2=2041\text{--}2060,
\]

\[
P_3=2081\text{--}2100.
\]

Interpretation:

- \(P_1\): near term;
- \(P_2\): mid term;
- \(P_3\): late century.

Clarify that:

- all temperature changes are relative to 1995–2014;
- the \(2^\circ\mathrm{C}\) and \(3^\circ\mathrm{C}\) thresholds refer to regional JJA warming;
- these thresholds are not equivalent to global pre-industrial policy targets.

---

## 2.4 Fixed-Scenario Design and Equal Model Weighting

### Content to Include

- All future simulations use SSP370.
- Scenario uncertainty is not included in the decomposition.
- Define total fixed-scenario uncertainty as:

\[
U_{\mathrm{total}}
=
U_{\mathrm{internal}}
+
U_{\mathrm{model}}.
\]

- Apply equal model weighting to:
  - the multi-model mean;
  - averaged internal variances;
  - the empirical mixture distribution;
  - threshold exceedance probabilities.
- Clarify the scope:
  - conditional on SSP370;
  - conditional on the selected five models;
  - conditional on JJA;
  - conditional on 20-year regional means.

---

# 3. Methods

## 3.1 Analytical Framework and Statistical Targets

### Indices

- \(m\): model;
- \(r\): ensemble member;
- \(R\): region;
- \(P\): future period;
- \(y\): year;
- \(g\): grid cell.

### Core Response Variable

\[
Y_{m,r,R,P}.
\]

This represents 20-year mean regional JJA warming for a specific model, member, region, and period.

### Main Statistical Targets

- model-specific forced response:
  \[
  \overline Y_{m,R,P};
  \]
- multi-model mean forced response:
  \[
  \overline Y_{\cdot,R,P};
  \]
- internal uncertainty:
  \[
  U_{\mathrm{internal},R,P};
  \]
- model uncertainty:
  \[
  U_{\mathrm{model},R,P};
  \]
- total uncertainty:
  \[
  U_{\mathrm{total},R,P};
  \]
- contribution rates;
- prediction quantiles;
- signal-to-noise ratios;
- exceedance probabilities.

### Analytical Logic

\[
\text{warming magnitude}
\rightarrow
\text{uncertainty source}
\rightarrow
\text{distributional spread}
\rightarrow
\text{signal clarity}
\rightarrow
\text{threshold risk}.
\]

---

## 3.2 Construction of the Regional Summer Warming Indicator

### 3.2.1 JJA and Spatial Aggregation

#### Unit Conversion

If `tas` is stored in Kelvin:

\[
T(^\circ\mathrm C)
=
T(\mathrm K)-273.15.
\]

#### Day-Weighted JJA Mean

\[
T^{\mathrm{JJA}}_{m,r,y,g}
=
\frac{
30T_{m,r,y,6,g}
+
31T_{m,r,y,7,g}
+
31T_{m,r,y,8,g}
}{92}.
\]

#### Cosine-Latitude Weights

\[
w_g
=
\frac{\cos(\phi_g)}
{\sum_{h\in R}\cos(\phi_h)}.
\]

#### Regional Annual JJA Mean

\[
I_{m,r,y,R}
=
\sum_{g\in R}
w_gT^{\mathrm{JJA}}_{m,r,y,g}.
\]

Explain that the procedure first performs seasonal aggregation and then regional spatial aggregation.

---

### 3.2.2 Baseline Anomalies and Period Means

#### Model-Member-Specific Baseline

\[
I_{m,r,P_0,R}
=
\frac{1}{|P_0|}
\sum_{y\in P_0}
I_{m,r,y,R}.
\]

#### Annual Anomaly

\[
\Delta I_{m,r,y,R}
=
I_{m,r,y,R}
-
I_{m,r,P_0,R}.
\]

#### Period-Mean Warming

\[
Y_{m,r,R,P}
=
\frac{1}{|P|}
\sum_{y\in P}
\Delta I_{m,r,y,R}.
\]

Explain that:

- the baseline is calculated separately for every model, member, and region;
- the analysis focuses on simulated change rather than absolute climatology;
- \(Y_{m,r,R,P}\) is the core response variable for all later calculations.

---

## 3.3 Estimation of Forced Responses and Uncertainty Components

### 3.3.1 Model-Specific and Multi-Model Forced Responses

#### Model-Specific Forced Response

\[
\overline Y_{m,R,P}
=
\frac{1}{n_m}
\sum_{r=1}^{n_m}
Y_{m,r,R,P}.
\]

Explain that member averaging suppresses member-specific internal fluctuations and that the ensemble mean is interpreted as an estimate of the model-specific forced response.

Do not state that internal variability is completely removed.

#### Multi-Model Mean Forced Response

\[
\overline Y_{\cdot,R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}
\overline Y_{m,R,P}.
\]

Explain that the analysis first averages within each model and then applies equal weighting across model means.

---

### 3.3.2 Within-Model and Between-Model Variance

#### Within-Model Variance

\[
s^2_{\mathrm{internal},m,R,P}
=
\frac{1}{n_m-1}
\sum_{r=1}^{n_m}
\left(
Y_{m,r,R,P}
-
\overline Y_{m,R,P}
\right)^2.
\]

#### Equal-Model-Weighted Internal Uncertainty

\[
U_{\mathrm{internal},R,P}
=
\frac{1}{M}
\sum_{m=1}^{M}
s^2_{\mathrm{internal},m,R,P}.
\]

\[
\sigma_{\mathrm{internal},R,P}
=
\sqrt{U_{\mathrm{internal},R,P}}.
\]

#### Between-Model Uncertainty

\[
U_{\mathrm{model},R,P}
=
\frac{1}{M-1}
\sum_{m=1}^{M}
\left(
\overline Y_{m,R,P}
-
\overline Y_{\cdot,R,P}
\right)^2.
\]

\[
\sigma_{\mathrm{model},R,P}
=
\sqrt{U_{\mathrm{model},R,P}}.
\]

Explain that:

- internal variability is within-model variation;
- model uncertainty is variation among model ensemble means;
- variance is used for additive decomposition;
- standard deviation expresses uncertainty magnitude in degrees Celsius.

---

### 3.3.3 Total Uncertainty and Contribution Rates

#### Total Variance

\[
U_{\mathrm{total},R,P}
=
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}.
\]

#### Total Standard Deviation

\[
\sigma_{\mathrm{total},R,P}
=
\sqrt{
U_{\mathrm{internal},R,P}
+
U_{\mathrm{model},R,P}
}.
\]

Emphasize that variances are added before taking the square root.

#### Contribution Rates

\[
C_{\mathrm{internal},R,P}
=
\frac{
U_{\mathrm{internal},R,P}
}{
U_{\mathrm{total},R,P}
},
\]

\[
C_{\mathrm{model},R,P}
=
\frac{
U_{\mathrm{model},R,P}
}{
U_{\mathrm{total},R,P}
}.
\]

Check:

\[
C_{\mathrm{internal},R,P}
+
C_{\mathrm{model},R,P}
=
1.
\]

---

## 3.4 Distribution-Based Interpretation of Projection Uncertainty

### 3.4.1 Equal-Model-Weighted Prediction Ranges

#### Empirical Mixture Distribution

\[
F_{R,P}(y)
=
\frac{1}{M}
\sum_{m=1}^{M}
\frac{1}{n_m}
\sum_{r=1}^{n_m}
\mathbf 1
\left(
Y_{m,r,R,P}\le y
\right).
\]

#### Quantiles

\[
Q_{q,R,P}
=
F^{-1}_{R,P}(q),
\qquad
q\in\{0.05,0.50,0.95\}.
\]

#### 90% Prediction Range

\[
\mathrm{PI}_{90,R,P}
=
[
Q_{0.05,R,P},
Q_{0.95,R,P}
].
\]

#### Range Width

\[
W_{90,R,P}
=
Q_{0.95,R,P}
-
Q_{0.05,R,P}.
\]

Explain that:

- each model receives the same total weight;
- the range includes within-model and between-model spread;
- the result is expressed directly in degrees Celsius.

---

### 3.4.2 Signal-to-Noise Ratios

#### Signal

\[
\mathrm{Signal}_{R,P}
=
\left|
\overline Y_{\cdot,R,P}
\right|.
\]

#### Internal Signal-to-Noise Ratio

\[
\mathrm{SNR}^{\mathrm{internal}}_{R,P}
=
\frac{
|\overline Y_{\cdot,R,P}|
}{
\sigma_{\mathrm{internal},R,P}
}.
\]

This asks whether the warming signal has emerged from internal variability.

#### Total Signal-to-Noise Ratio

\[
\mathrm{SNR}^{\mathrm{total}}_{R,P}
=
\frac{
|\overline Y_{\cdot,R,P}|
}{
\sigma_{\mathrm{total},R,P}
}.
\]

This asks whether the warming signal is clear relative to total fixed-scenario uncertainty.

#### Descriptive Interpretation

- SNR < 1: noise is larger than the signal;
- SNR ≈ 1: signal and noise have similar magnitude;
- SNR > 1: the signal is larger than the noise.

Qualification:

- SNR is a descriptive diagnostic;
- it is not a formal hypothesis test;
- SNR > 1 is not equivalent to formal statistical significance.

---

### 3.4.3 Threshold Exceedance Probabilities

#### Thresholds

\[
\theta
\in
\{
2^\circ\mathrm C,
3^\circ\mathrm C
\}.
\]

#### Model-Level Probability

\[
p_{m,R,P}(\theta)
=
\frac{1}{n_m}
\sum_{r=1}^{n_m}
\mathbf 1
\left(
Y_{m,r,R,P}>\theta
\right).
\]

#### Equal-Model-Weighted Probability

\[
p_{R,P}(\theta)
=
\frac{1}{M}
\sum_{m=1}^{M}
p_{m,R,P}(\theta).
\]

Explain that:

- exceedance probability depends on both distribution location and spread;
- thresholds refer to regional JJA 20-year mean warming relative to 1995–2014;
- they do not refer to a single year;
- they do not represent global Paris Agreement thresholds.

#### Summary of the Three Diagnostics

- Prediction range: How wide is the distribution?
- Signal-to-noise ratio: How clear is the signal?
- Exceedance probability: How likely is the threshold to be exceeded?

---

## 3.5 Robustness and Sensitivity Assessment

### 3.5.1 Hierarchical Bootstrap

#### Resampling Structure

At each bootstrap iteration:

1. resample the five models with replacement;
2. within each selected model, resample members with replacement;
3. recalculate all target statistics.

Bootstrap repetitions:

\[
B=1000.
\]

#### 95% Percentile Interval

\[
\mathrm{CI}_{95\%}(Q)
=
[
Q^*_{2.5\%},
Q^*_{97.5\%}
].
\]

Recalculate:

- internal, model, and total uncertainty;
- contribution rates;
- internal and total signal-to-noise ratios;
- threshold exceedance probabilities.

Explain that bootstrap intervals evaluate the stability of estimates under finite model-member sampling and do not represent all possible model structures.

---

### 3.5.2 Balanced-Member Sensitivity Analysis

#### Motivation

- Original ensemble sizes range from 21 to 50.
- The analysis checks whether unequal member counts affect the main findings.

#### Procedure

Randomly select from each model:

\[
n_m^{\mathrm{sub}}=20.
\]

Each run uses:

\[
5\times20=100
\]

members.

Repeat the subsampling:

\[
100
\]

times.

#### Recalculated Metrics

- internal uncertainty;
- model uncertainty;
- total uncertainty;
- contribution rates;
- internal and total signal-to-noise ratios.

#### Comparison

- full-member estimates;
- average balanced-member estimates;
- absolute differences;
- comparison with the 1:1 line.

---

# 4. Results

## 4.1 Projected Warming and Divergence among Model Responses

### Overall Warming Pattern

- All regions warm from the near term to the late century.
- Multi-model mean warming is positive for every region-period combination.
- Warming magnitude increases with projection lead time.

### Regional Comparison

Near term:

- MED: approximately \(1.29^\circ\mathrm C\);
- NEU: approximately \(0.98^\circ\mathrm C\);
- WCE: approximately \(1.38^\circ\mathrm C\).

Mid term:

- MED: approximately \(2.41^\circ\mathrm C\);
- NEU: approximately \(1.96^\circ\mathrm C\);
- WCE: approximately \(2.61^\circ\mathrm C\).

Late century:

- WCE: approximately \(5.44^\circ\mathrm C\);
- MED: approximately \(4.94^\circ\mathrm C\);
- NEU: approximately \(4.02^\circ\mathrm C\).

Main interpretation:

- WCE has the highest warming;
- MED is second;
- NEU has lower mean warming;
- regional warming is substantial but spatially uneven.

### Model-Specific Forced Responses

- All models show stronger warming with increasing lead time.
- Model-specific forced responses separate more clearly in the late century.
- The model range is particularly large in NEU.
- Report the model divergence without explaining its physical causes in this section.

### Recommended Figures

- Figure 2: Regional JJA warming time series;
- Figure 3: Model-specific forced responses.

---

## 4.2 Changing Structure of Projection Uncertainty

### Internal Variability

- MED has the lowest internal standard deviation.
- NEU and WCE have higher internal standard deviations.
- Internal variability changes little across future periods.
- Regional differences are larger than temporal differences.

### Model Uncertainty

- Model standard deviation increases substantially with projection lead time.
- NEU has the largest late-century model uncertainty.
- WCE and MED also show increasing model uncertainty.
- Regional differences become more pronounced in the late century.

### Total Uncertainty

- Total standard deviation increases from the near term to the late century in all regions.
- NEU has the highest total uncertainty in all three periods.
- The temporal increase in total uncertainty resembles the increase in model uncertainty.

### Contribution Rates

Near-term model contributions:

- MED: approximately 84.2%;
- NEU: approximately 79.8%;
- WCE: approximately 66.9%.

Late-century model contributions:

- MED: approximately 96.6%;
- NEU: approximately 96.8%;
- WCE: approximately 91.8%.

Emphasize that:

- model uncertainty is the larger component in every region-period combination;
- the contribution of internal variability declines over time;
- this does not mean that internal standard deviation continuously decreases;
- model variance grows much more rapidly.

### Recommended Figures

Main text:

- combined internal/model standard-deviation figure;
- stacked contribution-rate figure;
- total-uncertainty heatmap.

Appendix:

- repeated standalone regional-temporal figures.

---

## 4.3 Consequences of Uncertainty for Projection Interpretation

### 4.3.1 Widening Prediction Ranges and Regional Contrasts

Report that:

- prediction ranges widen over time in all regions;
- late-century 90% range widths are approximately:
  - MED: \(2.71^\circ\mathrm C\);
  - NEU: \(4.26^\circ\mathrm C\);
  - WCE: \(3.02^\circ\mathrm C\).
- NEU does not have the highest mean warming but has the widest range.
- WCE has the highest mean warming but not the highest uncertainty.
- Mean and median are broadly similar, but this is not sufficient to claim strict normality.

Core result:

> Warming magnitude and projection spread are distinct properties.

Recommended figure:

- Figure 8: Warming distributions and 90% prediction ranges.

---

### 4.3.2 Signal Emergence and Total Signal Clarity

Report that:

- all total signal-to-noise ratios are greater than 1;
- NEU has the lowest total signal-to-noise ratio;
- MED and WCE have higher late-century total signal-to-noise ratios;
- internal signal-to-noise ratios are much larger than total signal-to-noise ratios.

Late-century internal signal-to-noise ratios:

- MED: approximately 25.6;
- NEU: approximately 13.0;
- WCE: approximately 16.2.

Core result:

> The warming signal is large relative to the internal variability of 20-year mean warming, but model disagreement substantially reduces total signal clarity.

Recommended figure:

- combined total and internal signal-to-noise figure;
- alternatively, move the internal signal-to-noise figure to the appendix.

---

### 4.3.3 Distributional Spread and Threshold Risk

#### Near Term

- \(P(\Delta T>2^\circ\mathrm C)\) is low.
- \(P(\Delta T>3^\circ\mathrm C)=0\) in all regions.

#### Mid Term

For:

\[
P(\Delta T>2^\circ\mathrm C)
\]

- MED: approximately 69.1%;
- NEU: approximately 43.2%;
- WCE: approximately 77.0%.

For:

\[
P(\Delta T>3^\circ\mathrm C)
\]

- MED: approximately 21.6%;
- NEU: approximately 13.8%;
- WCE: approximately 34.1%.

#### Late Century

For MED and WCE:

\[
P(\Delta T>2^\circ\mathrm C)=1,
\]

\[
P(\Delta T>3^\circ\mathrm C)=1.
\]

For NEU:

\[
P(\Delta T>2^\circ\mathrm C)\approx94.8\%,
\]

\[
P(\Delta T>3^\circ\mathrm C)\approx60.6\%.
\]

Core interpretation:

- probabilities increase as warming distributions shift to higher values;
- threshold risk depends on both distribution center and spread;
- NEU’s wider distribution maintains greater uncertainty around the \(3^\circ\mathrm C\) threshold.

### Recommended Figures

- threshold exceedance probability chart;
- mid-century distributions relative to the thresholds.

---

## 4.4 Robustness of the Main Findings

### Hierarchical Bootstrap Results

- Internal standard-deviation intervals are relatively narrow.
- Intervals for model-related metrics, total uncertainty, and contribution rates are wider.
- Mid-term threshold probabilities are less stable than probabilities near zero or one.
- The main qualitative patterns remain supported.

### Balanced-Member Sensitivity Results

- Full-member and balanced estimates are very similar.
- Points lie close to the 1:1 line.
- Differences in total standard deviation and total signal-to-noise ratio are small.
- Regional rankings do not change.
- Temporal patterns do not change.
- The model-dominance conclusion does not change.

### Section Conclusion

> The robustness analyses support the main qualitative findings, although exact between-model contributions remain conditional on the five-model sample.

---

# 5. Discussion

## 5.1 Temporal Averaging and the Dominance of Model Uncertainty

### Main Uncertainty Pattern

- Internal variability differs across regions.
- It remains relatively stable across future periods.
- Model uncertainty increases with projection lead time.
- Total uncertainty therefore becomes increasingly dominated by model uncertainty.

### Central Role of 20-Year Averaging

The response variable is:

\[
Y_{m,r,R,P}
=
\frac{1}{20}
\sum_{y\in P}
\Delta I_{m,r,y,R}.
\]

Explain that:

- the analysis does not use annual JJA anomalies as its final target;
- it uses mean warming over a continuous 20-year period;
- warm-year and cool-year deviations partially cancel;
- member-to-member spread of 20-year means is generally smaller than annual spread.

A statistical approximation is:

\[
\operatorname{Var}(\overline X)
\approx
\frac{\sigma^2}{n_{\mathrm{eff}}}.
\]

Explain that:

- climate years may be autocorrelated;
- \(n_{\mathrm{eff}}\) may therefore be smaller than 20;
- nevertheless, 20-year averaging still suppresses a substantial amount of interannual variability.

### Effect on Contribution Rates

\[
C_{\mathrm{internal}}
=
\frac{
U_{\mathrm{internal}}
}{
U_{\mathrm{internal}}
+
U_{\mathrm{model}}
}.
\]

Explain that:

- temporal averaging reduces within-model variance;
- persistent model-response differences remain;
- internal contribution is therefore relatively low;
- model contribution becomes relatively high.

Core wording:

> The relatively low internal contribution does not imply that internal variability is generally unimportant. It reflects the fact that the prediction target is a 20-year mean regional warming indicator.

### Differences from Previous Work

Previous studies may use:

- annual values;
- shorter averaging windows;
- trends;
- grid-cell indicators;
- other seasons;
- extreme temperature;
- multiple scenarios.

Therefore:

- contribution rates should not be compared without considering the prediction target;
- the high model contribution in this study is likely influenced by 20-year averaging;
- temporal averaging should not be treated as the only possible explanation.

Other relevant factors include:

- the selected five models;
- regional averaging;
- the JJA indicator;
- baseline definition;
- fixed SSP370;
- model weighting;
- the variance estimator.

---

## 5.2 Signal Emergence, Model Disagreement, and Risk Interpretation

### Internal Signal-to-Noise Ratio and 20-Year Averaging

\[
\mathrm{SNR}^{\mathrm{internal}}
=
\frac{
|\overline Y|
}{
\sigma_{\mathrm{internal}}
}.
\]

Explain that:

- mean warming increases over time;
- 20-year averaging reduces internal standard deviation;
- internal signal-to-noise ratios are therefore high.

Accurate interpretation:

> The warming signal is large relative to the internal variability of 20-year mean regional warming.

Avoid the broader claim:

> Internal variability is negligible at all temporal scales.

### Signal Emergence versus Model Agreement

Distinguish:

- signal emergence:
  - whether warming is larger than internal variability;
- projection agreement:
  - whether models provide similar estimates of warming magnitude.

The results imply that:

- models broadly agree that regional warming occurs;
- models agree less precisely on the amount of warming.

Core sentence:

> Signal emergence does not imply precise projection agreement.

### Regional Interpretation

#### WCE

- highest late-century mean warming;
- relatively high total signal-to-noise ratio;
- high late-century exceedance probabilities.

#### MED

- strong warming;
- lower internal variability;
- high threshold exceedance probabilities.

#### NEU

- lower mean warming;
- highest total uncertainty;
- widest prediction range;
- lower total signal-to-noise ratio;
- greater uncertainty for \(3^\circ\mathrm C\) exceedance.

### Joint Interpretation of Diagnostics

- Prediction range:
  - absolute spread.
- Signal-to-noise ratio:
  - signal relative to spread.
- Threshold probability:
  - threshold position within the distribution.

Core conclusion:

> Climate-risk interpretation depends on both distribution location and distribution spread.

---

## 5.3 Relation to Previous Work and Overall Interpretation

### Findings Consistent with Previous Work

- Large ensembles allow within-model internal variability to be estimated.
- Ensemble means provide estimates of model-specific forced responses.
- Model uncertainty becomes increasingly important with projection lead time.
- Variance decomposition benefits from distribution-based interpretation.
- Internal variability and model uncertainty can be understood as aleatoric-like and epistemic-like components, respectively.

### Overall Interpretation of Contribution-Rate Differences

Emphasize that contribution rates depend on:

- temporal scale;
- spatial scale;
- climate indicator;
- model sample;
- scenario design;
- projection horizon.

This study is:

- regional;
- seasonal;
- based on 20-year means;
- conditional on SSP370.

Its percentages should therefore not be compared directly with studies based on annual values or shorter periods.

### Brief Interpretation of Robustness

- Hierarchical bootstrap supports the main qualitative findings.
- Balanced-member analysis shows that unequal ensemble sizes do not drive the results.
- The high model contribution is not caused simply by CESM2 or ACCESS having more members.
- The five-model sample still limits the interpretation of exact between-model variance.

### Brief Scope Statement

State in one paragraph that:

- results are conditional on SSP370;
- only five models are included;
- only JJA mean temperature is analyzed;
- only three European regions are considered;
- thresholds refer to regional baseline-relative changes;
- model spread is not complete real-world epistemic uncertainty.

### Discussion Conclusion

> Overall, uncertainty attribution depends not only on the climate-model ensemble but also on the definition of the prediction target. For 20-year mean regional summer warming, temporal averaging substantially reduces within-model variability, leaving persistent differences among model forced responses as the dominant source of fixed-scenario uncertainty.

---

# 6. Conclusion

## Paragraph 1: Study Design

Summarize:

- MMLEAv2;
- five large-ensemble models;
- 166 members;
- NEU, WCE, and MED;
- fixed SSP370;
- 20-year mean JJA warming;
- hierarchical uncertainty decomposition.

## Paragraph 2: Answers to RQ1 and RQ2

Summarize:

- all regions warm substantially;
- WCE has the highest late-century mean warming;
- internal variability differs across regions but remains relatively stable across periods;
- model uncertainty increases strongly with projection lead time;
- late-century total uncertainty is mainly model-driven;
- NEU does not have the highest mean warming but has the highest total uncertainty.

## Paragraph 3: Answer to RQ3

Summarize:

- internal signal-to-noise ratios show that warming is clearly larger than the internal variability of 20-year means;
- lower total signal-to-noise ratios show that model disagreement limits confidence in the exact warming magnitude;
- prediction ranges and exceedance probabilities show that risk depends on both distribution center and spread.

## Paragraph 4: Overall Interpretation

Summarize:

- robustness analyses support the main qualitative findings;
- unequal ensemble sizes do not drive the conclusions;
- contribution rates depend on temporal aggregation;
- 20-year averaging is central to understanding the relatively low internal contribution.

Suggested final sentence:

> Regional summer warming is clear, but its exact magnitude remains uncertain. Separating internal variability from model disagreement and interpreting both through prediction ranges, signal-to-noise ratios, and exceedance probabilities provides a fuller description than reporting the multi-model mean alone.

---

# References

## Statistical Uncertainty

- Gruber et al.:
  - aleatoric and epistemic uncertainty.

## Climate Uncertainty Decomposition

- Hawkins and Sutton.

## Large Ensembles and Internal Variability

- Deser et al.;
- McKinnon and Deser;
- Maher et al.;
- Milinski et al.

## Multi-Model Large Ensembles

- Lehner et al.

## Probabilistic Climate Projections

- Tebaldi and Knutti.

## Dataset and Study Design

- IPCC AR6;
- MMLEAv2;
- Iturbide et al.;
- O’Neill et al.;
- Simpson et al.

## Robustness

- Saravanan et al.;
- Milinski et al.

---

# Appendices

## Appendix A. Additional Formula Details

Include:

- complete index definitions;
- JJA and spatial-weighting formulas;
- baseline and anomaly formulas;
- full variance decomposition;
- empirical mixture distribution;
- signal-to-noise ratios;
- exceedance probabilities;
- bootstrap algorithm.

## Appendix B. Model and Member Selection

Include:

- full member lists;
- CESM2 forcing-selection rules;
- CanESM5 p1 and remapping rules;
- raw-data inventory;
- missing-data checks.

## Appendix C. Complete Result Tables

Include:

- model-specific forced responses;
- variance and standard-deviation results;
- contribution rates;
- prediction quantiles;
- signal-to-noise ratios;
- threshold probabilities;
- master regional-temporal summary.

## Appendix D. Supplementary Figures

Include:

- standalone internal-standard-deviation figures;
- standalone model-standard-deviation figures;
- repeated regional-temporal comparisons;
- supplementary signal-to-noise figures;
- additional threshold-distribution figures.

## Appendix E. Bootstrap Diagnostics

Include:

- complete confidence intervals;
- bootstrap distributions;
- metric-specific plots;
- random seed;
- implementation details.

## Appendix F. Balanced-Member Sensitivity Results

Include:

- 100 subsampling runs;
- full versus balanced estimates;
- absolute and relative differences;
- 1:1 plots;
- region-period-specific tables.

---

# Final Table of Contents

```text
Abstract

1. Introduction
   1.1 Background and Motivation: Uncertainty in Regional Climate Projections
   1.2 Conceptual and Literature Framework
       1.2.1 Statistical Concepts of Uncertainty
       1.2.2 Climate-Specific Uncertainty and Its Statistical Interpretation
       1.2.3 Hierarchical Large-Ensemble Framework
       1.2.4 Fixed-Scenario and Distributional Interpretation
   1.3 Study Aim and Research Questions
       1.3.1 Study Aim
       1.3.2 Study Scope
       1.3.3 Research Questions
       1.3.4 Analytical Approach

2. Data and Study Design
   2.1 MMLEAv2 Dataset and Climate Variable
   2.2 Model and Ensemble-Member Selection
   2.3 Study Regions and Time Periods
   2.4 Fixed-Scenario Design and Equal Model Weighting

3. Methods
   3.1 Analytical Framework and Statistical Targets
   3.2 Construction of the Regional Summer Warming Indicator
       3.2.1 JJA and Spatial Aggregation
       3.2.2 Baseline Anomalies and Period Means
   3.3 Estimation of Forced Responses and Uncertainty Components
       3.3.1 Model-Specific and Multi-Model Forced Responses
       3.3.2 Within-Model and Between-Model Variance
       3.3.3 Total Uncertainty and Contribution Rates
   3.4 Distribution-Based Interpretation of Projection Uncertainty
       3.4.1 Equal-Model-Weighted Prediction Ranges
       3.4.2 Signal-to-Noise Ratios
       3.4.3 Threshold Exceedance Probabilities
   3.5 Robustness and Sensitivity Assessment
       3.5.1 Hierarchical Bootstrap
       3.5.2 Balanced-Member Sensitivity Analysis

4. Results
   4.1 Projected Warming and Divergence among Model Responses
   4.2 Changing Structure of Projection Uncertainty
   4.3 Consequences of Uncertainty for Projection Interpretation
       4.3.1 Widening Prediction Ranges and Regional Contrasts
       4.3.2 Signal Emergence and Total Signal Clarity
       4.3.3 Distributional Spread and Threshold Risk
   4.4 Robustness of the Main Findings

5. Discussion
   5.1 Temporal Averaging and the Dominance of Model Uncertainty
   5.2 Signal Emergence, Model Disagreement, and Risk Interpretation
   5.3 Relation to Previous Work and Overall Interpretation

6. Conclusion

References

Appendices
   A. Additional Formula Details
   B. Model and Member Selection
   C. Complete Result Tables
   D. Supplementary Figures
   E. Bootstrap Diagnostics
   F. Balanced-Member Sensitivity Results
```
