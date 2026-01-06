import numpy as np
import pandas as pd
import os


def generate_panel_data(
    n_units=200,
    n_periods=20,
    treatment_start=10,
    treatment_effect=5.0,
    time_trend=0.3,
    noise_std=1.0,
    seed=42,
):
    """
    Generates panel data with STRICT parallel trends.

    - Identical time trend for treatment and control
    - No pre-treatment differences
    - Treatment effect activates ONLY after intervention
    """

    rng = np.random.default_rng(seed)

    units = np.arange(n_units)
    times = np.arange(n_periods)

    df = pd.DataFrame(
        [(u, t) for u in units for t in times],
        columns=["unit", "time"],
    )

    # Random treatment assignment (fixed over time)
    treated_units = rng.choice(units, size=n_units // 2, replace=False)
    df["treatment"] = df["unit"].isin(treated_units).astype(int)

    # Post indicator
    df["post"] = (df["time"] >= treatment_start).astype(int)

    # Shared baseline (no group differences)
    base_level = 10.0

    # Shared time trend (PARALLEL TRENDS)
    df["time_trend"] = time_trend * df["time"]

    # Treatment effect ONLY after intervention
    df["treatment_effect"] = (
        df["treatment"] * df["post"] * treatment_effect
    )

    # Noise
    df["noise"] = rng.normal(0, noise_std, size=len(df))

    # Final outcome
    df["outcome"] = (
        base_level
        + df["time_trend"]
        + df["treatment_effect"]
        + df["noise"]
    )

    return df


if __name__ == "__main__":
    df = generate_panel_data()

    output_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "simulated_panel.csv"
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print("Synthetic panel data generated:", output_path)
