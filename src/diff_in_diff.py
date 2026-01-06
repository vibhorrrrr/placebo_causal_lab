import pandas as pd
import numpy as np

def diff_in_diff(df):
    """
    Expects columns:
    - outcome
    - treatment (0/1)
    - post (0/1)
    """

    treated_pre = df[(df.treatment == 1) & (df.post == 0)].outcome.mean()
    treated_post = df[(df.treatment == 1) & (df.post == 1)].outcome.mean()

    control_pre = df[(df.treatment == 0) & (df.post == 0)].outcome.mean()
    control_post = df[(df.treatment == 0) & (df.post == 1)].outcome.mean()

    did = (treated_post - treated_pre) - (control_post - control_pre)

    return {
        "did_estimate": did,
        "treated_pre": treated_pre,
        "treated_post": treated_post,
        "control_pre": control_pre,
        "control_post": control_post,
    }
