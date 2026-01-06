import pandas as pd
from pathlib import Path
from placebo_causal_lab.src.diff_in_diff import diff_in_diff
from placebo_causal_lab.src.placebo_utils import placebo_group

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "simulated_panel.csv"

df = pd.read_csv(DATA_PATH)

placebo_df = placebo_group(df, seed=42)
results = diff_in_diff(placebo_df)

print("PLACEBO GROUP TEST")
print("------------------")
print(f"Estimated effect: {results['did_estimate']:.2f}")
