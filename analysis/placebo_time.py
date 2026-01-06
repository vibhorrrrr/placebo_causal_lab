import pandas as pd
from pathlib import Path
from placebo_causal_lab.src.diff_in_diff import diff_in_diff
from placebo_causal_lab.src.placebo_utils import placebo_time

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "simulated_panel.csv"
df = pd.read_csv(DATA_PATH)

# IMPORTANT: keep ONLY pre-treatment data
true_treatment_time = df.loc[df.post == 1, "time"].min()
df_pre = df[df.time < true_treatment_time].copy()

fake_time = df_pre.time.min() + 3
placebo_df = placebo_time(df_pre, fake_time)

results = diff_in_diff(placebo_df)

print("PLACEBO TIME TEST (PRE-TREATMENT ONLY)")
print("--------------------------------------")
print(f"Fake intervention at t = {fake_time}")
print(f"Estimated effect: {results['did_estimate']:.2f}")
