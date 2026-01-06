import pandas as pd
from pathlib import Path
from placebo_causal_lab.src.diff_in_diff import diff_in_diff

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "simulated_panel.csv"

df = pd.read_csv(DATA_PATH)

results = diff_in_diff(df)

print("REAL EFFECT")
print("-----------")
print(f"DiD estimate: {results['did_estimate']:.2f}")
