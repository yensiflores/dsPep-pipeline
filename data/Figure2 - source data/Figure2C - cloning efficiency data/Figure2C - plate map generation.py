"""
Figure 2C plate-layout panel for the dsPep methods paper.

Draws the 96-well transformation plate as it was set up and screened. Every
feature is read from "Figure2C - OD600 per well.csv" and "Figure2C - colony PCR
per well.csv", so the panel cannot drift from the deposited data:

- the four conditions occupy row-pairs (A/B, C/D, E/F, G/H)
- plate column 7 holds the controls
- plate columns 2, 6 and 10 were never carried into the colony PCR and Sanger
  grids, so those wells have no call in the 2024 screen

Run with no arguments; writes into "Figure2C - generated" beside this script.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 8,
    "axes.labelsize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 7,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})

HERE = Path(__file__).resolve().parent
OD_CSV  = HERE / "Figure2C - OD600 per well.csv"
PCR_CSV = HERE / "Figure2C - colony PCR per well.csv"
OUT_DIR = HERE / "Figure2C - generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

CONTROL_GREY = "#bdbdbd"
ROWS = list("ABCDEFGH")
COLS = list(range(1, 13))

# Strain sets the hue, cell volume the shade within it.
COLOUR = {
    "BL21(DE3), 50 uL":      "#2f5f8f",
    "Rosetta-gami 2, 50 uL": "#b35c1e",
    "BL21(DE3), 25 uL":      "#6fa0cc",
    "Rosetta-gami 2, 25 uL": "#e0944f",
}
SHORT = {
    "BL21(DE3), 50 uL":      "BL21(DE3)\n50 \u00b5L",
    "Rosetta-gami 2, 50 uL": "Rosetta-gami 2\n50 \u00b5L",
    "BL21(DE3), 25 uL":      "BL21(DE3)\n25 \u00b5L",
    "Rosetta-gami 2, 25 uL": "Rosetta-gami 2\n25 \u00b5L",
}


def load():
    """Join the OD600 file to the colony PCR file, well by well."""
    with OD_CSV.open(newline="") as fh:
        wells = {r["plate_well"]: r for r in csv.DictReader(fh)}
    with PCR_CSV.open(newline="") as fh:
        for r in csv.DictReader(fh):
            wells[r["plate_well"]]["colony_pcr"] = r["call_2024_bench"]
    return wells


def main():
    wells = load()
    missing = [f"{r}{c}" for r in ROWS for c in COLS if f"{r}{c}" not in wells]
    if missing:
        raise ValueError(f"wells absent from the deposited CSV: {missing}")

    fig, ax = plt.subplots(figsize=(5.0, 2.9))

    for i, row in enumerate(ROWS):
        for col in COLS:
            rec = wells[f"{row}{col}"]
            cond = rec["condition"]
            screened = bool(rec["colony_pcr"].strip())
            if rec["well_type"] == "control":
                face, edge, lw = CONTROL_GREY, "#333333", 0.9
            elif screened:
                face, edge, lw = COLOUR[cond], COLOUR[cond], 0.6
            else:
                face, edge, lw = "white", COLOUR[cond], 1.0
            ax.add_patch(Circle((col, -i), 0.36, facecolor=face,
                                edgecolor=edge, linewidth=lw, zorder=3))

    # row-pair brackets with the condition on the right
    for k, row in enumerate(ROWS[::2]):
        cond = wells[f"{row}1"]["condition"]
        top, bot = -2 * k + 0.45, -2 * k - 1.45
        ax.plot([12.75, 13.05, 13.05, 12.75], [top, top, bot, bot],
                color="#555555", linewidth=0.8, clip_on=False, zorder=2)
        ax.text(13.25, (top + bot) / 2, SHORT[cond], va="center", ha="left",
                fontsize=7.5, color=COLOUR[cond], clip_on=False)

    ax.set_xlim(0.3, 13.1)
    ax.set_ylim(-7.8, 0.95)
    ax.set_xticks(COLS)
    ax.set_xticklabels([str(c) for c in COLS])
    ax.set_yticks([-i for i in range(8)])
    ax.set_yticklabels(ROWS)
    ax.xaxis.set_ticks_position("top")
    ax.xaxis.set_label_position("top")
    ax.set_xlabel("Plate column")
    ax.set_ylabel("Plate row")
    ax.set_aspect("equal")
    for side in ("top", "right", "bottom", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)

    handles = [
        Line2D([], [], marker="o", linestyle="none", markersize=7,
               markerfacecolor="#6fa0cc", markeredgecolor="#6fa0cc",
               label="Screened sample (fill colour = condition)"),
        Line2D([], [], marker="o", linestyle="none", markersize=7,
               markerfacecolor="white", markeredgecolor="#6fa0cc",
               markeredgewidth=1.0, label="Sample not screened (columns 2, 6, 10)"),
        Line2D([], [], marker="o", linestyle="none", markersize=7,
               markerfacecolor=CONTROL_GREY, markeredgecolor="#333333",
               label="Control (column 7)"),
    ]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.06),
              frameon=False, ncol=1, handletextpad=0.4, borderpad=0.0)

    ax.set_title("Each condition occupies one row-pair; nine of twelve columns "
                 "were screened", loc="left", fontsize=8, pad=18)

    out = OUT_DIR / "fig2_plate_map.svg"
    plt.savefig(out, format="svg", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out}")
    n_screened = sum(1 for r in wells.values()
                     if r["well_type"] == "sample" and r["colony_pcr"].strip())
    n_unscreened = sum(1 for r in wells.values()
                       if r["well_type"] == "sample" and not r["colony_pcr"].strip())
    n_control = sum(1 for r in wells.values() if r["well_type"] == "control")
    print(f"  samples screened {n_screened}, samples not screened {n_unscreened}, "
          f"controls {n_control}, total {n_screened + n_unscreened + n_control}")


if __name__ == "__main__":
    main()
