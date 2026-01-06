import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from placebo_causal_lab.src.diff_in_diff import diff_in_diff
from placebo_causal_lab.src.placebo_utils import placebo_distribution

# ------------------------
# Paths
# ------------------------
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "simulated_panel.csv"
FIG_PATH = ROOT / "figures" / "placebo_distribution_broken_axis.png"

# ------------------------
# Load data
# ------------------------
df = pd.read_csv(DATA_PATH)

# ------------------------
# Compute real & placebo effects
# ------------------------
real_effect = diff_in_diff(df)["did_estimate"]
placebos = placebo_distribution(df, diff_in_diff, n=500)

mu = np.mean(placebos)
sigma = np.std(placebos)
z = (real_effect - mu) / sigma

# ------------------------
# Create broken-axis plot
# ------------------------
fig, (ax_left, ax_right) = plt.subplots(
    1, 2,
    figsize=(11, 5),
    gridspec_kw={"width_ratios": [3, 1], "wspace": 0.05},
    sharey=True
)

# ------------------------
# Left panel: placebo distribution
# ------------------------
ax_left.hist(
    placebos,
    bins=30,
    color="#9e9e9e",
    edgecolor="black",
    alpha=0.85,
    label="Placebo Effects (Null Distribution)"
)

ax_left.axvline(
    mu,
    color="black",
    linestyle="--",
    linewidth=1.5,
    label="Placebo Mean"
)

ax_left.set_xlim(mu - 4 * sigma, mu + 4 * sigma)
ax_left.set_xlabel("Estimated Effect")
ax_left.set_ylabel("Frequency")

# ------------------------
# Right panel: observed effect
# ------------------------
ax_right.axvline(
    real_effect,
    color="red",
    linewidth=3,
    label="Observed Effect"
)

ax_right.set_xlim(real_effect - 0.3, real_effect + 0.3)
ax_right.set_xlabel("Estimated Effect")

# ------------------------
# Broken-axis markers
# ------------------------
d = 0.02
kwargs = dict(color="black", clip_on=False, linewidth=1.5)

ax_left.plot((1 - d, 1 + d), (-d, +d), transform=ax_left.transAxes, **kwargs)
ax_left.plot((1 - d, 1 + d), (1 - d, 1 + d), transform=ax_left.transAxes, **kwargs)

ax_right.plot((-d, +d), (-d, +d), transform=ax_right.transAxes, **kwargs)
ax_right.plot((-d, +d), (1 - d, 1 + d), transform=ax_right.transAxes, **kwargs)

# ------------------------
# Annotation box
# ------------------------
ax_left.text(
    0.02,
    0.97,
    f"Observed effect = {real_effect:.2f}\n"
    f"Placebo mean ≈ 0\n"
    f"σ = {sigma:.2f}\n"
    f"z ≈ {z:.1f}",
    transform=ax_left.transAxes,
    va="top",
    ha="left",
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.95)
)

# ------------------------
# Legend (inside plot, no overlap)
# ------------------------
ax_left.legend(loc="upper right", frameon=True)

# ------------------------
# Titles
# ------------------------
fig.suptitle(
    "Placebo Distribution vs Observed Effect",
    fontsize=15,
    y=1.05
)

fig.text(
    0.5,
    0.97,
    "Randomized and fake interventions produce ~0 effect; "
    "the observed effect lies far outside the empirical null distribution",
    ha="center",
    fontsize=10
)

# ------------------------
# Save & show
# ------------------------
plt.savefig(FIG_PATH, dpi=200, bbox_inches="tight")
plt.show()

# ------------------------
# Console summary
# ------------------------
print("PLACEBO DISTRIBUTION TEST")
print("-------------------------")
print(f"Observed effect: {real_effect:.2f}")
print(f"Placebo mean: {mu:.2f}")
print(f"Std dev: {sigma:.2f}")
print(f"z-score: {z:.1f}")
print(f"Saved figure → {FIG_PATH}")
