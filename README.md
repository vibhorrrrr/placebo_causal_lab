# Placebo Causal Lab

**Robust validation of causal inference using placebo and falsification tests**

---

## Abstract

Estimating causal effects from observational data is inherently fragile.
Naive estimators often confound treatment impact with noise, time trends, or group specific artifacts.

This project presents a systematic framework for stress testing causal inference models using placebo and falsification tests on panel data. Instead of reporting a single Difference in Differences estimate, the pipeline evaluates whether the estimated effect appears only under the true intervention and disappears under deliberately invalid assumptions.

The result is a causal estimate that is not only statistically significant but empirically validated against an explicit null distribution.

---

## Motivation

In applied settings such as policy evaluation, growth experimentation, pricing strategy, and product analytics, incorrect causal conclusions are costly.

Most analyses answer a narrow question:
Is the estimated effect non zero?

This project addresses a stronger question:
Would this effect still appear if the intervention were fake?

If the answer is yes, the model is unreliable.
If the answer is no, the causal claim is substantially stronger.

---

## Core contributions

This repository implements a complete causal validation workflow:

* Difference in Differences estimation under the true intervention
* Placebo time tests using pre treatment intervention dates
* Placebo group tests via randomized treatment assignment
* Empirical null distribution construction from repeated placebo runs
* Broken axis visualization to transparently compare scale separated effects

Together, these components evaluate whether an observed effect is structural or spurious.

---

## Repository structure

```
placebo_causal_lab/
│
├── data/
│   └── simulated_panel.csv
│
├── src/
│   ├── diff_in_diff.py
│   ├── generate_data.py
│   └── placebo_utils.py
│
├── analysis/
│   ├── real_effect.py
│   ├── placebo_time.py
│   ├── placebo_group.py
│   └── placebo_distribution.py
│
├── figures/
│   └── placebo_distribution_broken_axis.png
│
└── README.md
```

---

## Methodological overview

### 1. True effect estimation

A standard Difference in Differences estimator is applied using the correct treatment group and intervention time. This yields the observed causal estimate.

On its own, this step is insufficient for validation.

---

### 2. Placebo time falsification

The intervention date is reassigned to a pre treatment period where no real effect exists.

Expected outcome:
Estimated effect approximately zero

Interpretation:
A non zero estimate indicates temporal confounding or model misspecification.

---

### 3. Placebo group falsification

Treatment assignment is randomized across control units while preserving the original timing.

Expected outcome:
Estimated effect approximately zero

Interpretation:
A non zero estimate indicates group level bias rather than treatment impact.

---

### 4. Empirical null distribution

Hundreds of placebo interventions are simulated to construct an empirical distribution of false effects.

The observed effect is evaluated relative to this distribution using:

* Mean of placebo effects
* Standard deviation
* Standardized distance from the null

A credible causal effect must lie far outside the empirical null.

---

## Key result

The observed treatment effect is several orders of magnitude larger than any placebo generated effect.

* Placebo mean is approximately zero
* Placebo variance is tightly bounded
* Observed effect lies far outside the null support

This strongly suggests the effect is not driven by random assignment, timing artifacts, or statistical noise.

---

## Practical relevance

From a research perspective, this pipeline operationalizes best practices in causal falsification and robustness testing.

From a startup and product perspective, it enables:

* Safer decision making under observational data
* Early detection of false positives
* Defensible causal claims when randomized experiments are infeasible

This framework is particularly useful when:

* Controlled experiments cannot be run
* Interventions roll out non uniformly
* Strategic decisions depend on historical data
---

## Results

The results can be viewed by clicking the below link or directly accessing the `/RESULTS.md` file.

-> **[View results](./RESULTS.md)**

---

## How to run

```bash
python3 src/generate_data.py
python3 analysis/real_effect.py
python3 analysis/placebo_time.py
python3 analysis/placebo_group.py
python3 analysis/placebo_distribution.py
```

---

## Closing note

This project is intentionally restrained.

No unnecessary modeling complexity.
No decorative statistics.
No reliance on asymptotic assumptions alone.

A causal effect should disappear when the cause is fake.
If it does not, it should not be trusted.
