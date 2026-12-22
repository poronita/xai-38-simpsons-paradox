"""Fit with and without the confounder and compare the slope."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

SEED = 157


def make_data(n=900, seed=SEED):
    rng = np.random.default_rng(seed)
    group = rng.integers(0, 3, n)
    dose = group * 3 + rng.normal(0, 1, n)
    outcome = -1.0 * dose + group * 7 + rng.normal(0, 1, n)
    return dose, group, outcome


def slope(dose, outcome, group=None):
    X = dose[:, None]
    if group is not None:
        X = np.column_stack([dose, group == 1, group == 2])
    return float(LinearRegression().fit(X, outcome).coef_[0])


def run():
    dose, group, out = make_data()
    table = pd.DataFrame([{"model": "dose only", "dose_effect": slope(dose, out)},
                          {"model": "dose + group", "dose_effect": slope(dose, out, group)}])
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(dose, out, c=group, s=8, cmap="viridis")
    xs = np.linspace(dose.min(), dose.max(), 2)
    ax.plot(xs, np.polyval(np.polyfit(dose, out, 1), xs), "r", lw=2)
    ax.set_xlabel("dose")
    ax.set_ylabel("outcome")
    return table, fig


if __name__ == "__main__":
    from report import save

    save(*run())
