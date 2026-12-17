"""
Figure 5-figure supplement 1: the Ellman's L-cysteine standard curve.

Eight standards plus the negative control, with the linear fit used to convert
absorbance to free cysteine concentration throughout Figure 5.

Run with no arguments from this folder.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress

# ---------------------------------------------------------------------------
# Paths (resolved relative to this script)
# ---------------------------------------------------------------------------
BASE = Path(__file__).resolve().parent
STANDARDS_CSV = BASE / "ellmans raw" / "Fig5_standards_output.csv"
UNKNOWNS_CSV  = BASE / "ellmans raw" / "Fig5_unknowns_output.csv"
MERGED_CSV    = BASE / "Figure5AB - SEC and Ellman merged.csv"

OUT_DIR = BASE
PANEL_A_OUT = OUT_DIR / "Figure5 figure supplement 1 - L-cysteine standard curve.svg"

# ---------------------------------------------------------------------------
# Global style
# ---------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#dddddd",
    "grid.linewidth": 0.6,
    "axes.axisbelow": True,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})


# ---------------------------------------------------------------------------
# Panel A — Standard curve
# ---------------------------------------------------------------------------
def make_panel_a():
    df = pd.read_csv(STANDARDS_CSV)
    # Columns: Standard, uM_Concentration, Absorbance
    x = df["uM_Concentration"].to_numpy(dtype=float)
    y = df["Absorbance"].to_numpy(dtype=float)

    # Fit linear regression on the full series (standards + NC = 0)
    fit = linregress(x, y)
    slope, intercept, r_value = fit.slope, fit.intercept, fit.rvalue
    r2 = r_value ** 2

    fig, ax = plt.subplots(figsize=(5.0, 3.5))

    # Standards (S01-S08): blue circles. NC: open marker.
    is_nc = df["Standard"].astype(str).str.upper().eq("NC")
    ax.scatter(x[~is_nc], y[~is_nc],
               s=42, color="#1f6feb", edgecolor="black",
               linewidth=0.6, zorder=3, label="L-Cys standards")
    ax.scatter(x[is_nc], y[is_nc],
               s=42, facecolor="white", edgecolor="black",
               linewidth=0.8, zorder=3, label="Buffer blank")

    # Fit line across full x range
    xfit = np.linspace(0, x.max() * 1.05, 100)
    yfit = slope * xfit + intercept
    ax.plot(xfit, yfit, color="#d62728", linewidth=1.3,
            zorder=2, label="Linear fit")

    # Equation + R^2 text box
    sign = "+" if intercept >= 0 else "-"
    eqn = (f"y = {slope:.4f}·x {sign} {abs(intercept):.3f}\n"
           f"R² = {r2:.4f}")
    ax.text(0.04, 0.96, eqn, transform=ax.transAxes,
            ha="left", va="top",
            fontsize=9,
            bbox=dict(boxstyle="round,pad=0.4",
                      facecolor="white", edgecolor="#888888",
                      linewidth=0.6))

    ax.set_xlabel("[L-Cysteine] (µM)")
    ax.set_ylabel("A410")  # data column was labeled "410"
    ax.set_title("Ellman's standard curve")
    ax.set_xlim(left=-1.5)
    ax.set_ylim(bottom=0)
    ax.legend(loc="lower right", frameon=False)

    fig.tight_layout()
    fig.savefig(PANEL_A_OUT, format="svg", bbox_inches="tight")
    plt.close(fig)

    return {"slope": slope, "intercept": intercept, "r2": r2,
            "n_points": len(df)}


# ---------------------------------------------------------------------------
# Panel B — Free Cys per unknown + BSA controls
# ---------------------------------------------------------------------------
TARGET_ORDER = ["Target9", "Target2", "Target7", "Target4", "Target8", "Target5"]


if __name__ == "__main__":
    info = make_panel_a()
    print("Standard curve:", info)
    print(f"Wrote {PANEL_A_OUT}")
