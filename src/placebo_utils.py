import numpy as np
import pandas as pd
from copy import deepcopy

def placebo_time(df, fake_time):
    """
    Assigns a fake intervention time.
    """
    placebo_df = deepcopy(df)
    placebo_df["post"] = (placebo_df.time >= fake_time).astype(int)
    return placebo_df


def placebo_group(df, seed=None):
    """
    Randomly assigns treatment labels.
    """
    placebo_df = deepcopy(df)
    rng = np.random.default_rng(seed)
    placebo_df["treatment"] = rng.permutation(placebo_df["treatment"].values)
    return placebo_df


def placebo_distribution(df, diff_func, n=500):
    """
    Runs repeated placebo tests.
    """
    estimates = []

    for i in range(n):
        fake_df = placebo_group(df, seed=i)
        result = diff_func(fake_df)
        estimates.append(result["did_estimate"])

    return np.array(estimates)
