"""
Figure 2 panels D and E generation for dsPep methods paper.

Data layout assumptions for Panel C(i) (transformation OD600 heatmap):
- Source: the three per-assay files beside this script, one row per plate well:
  "Figure2C - OD600 per well.csv", "Figure2C - colony PCR per well.csv" and
  "Figure2C - Sanger per well.csv".
- Column B ("600 nm Abs.") holds 96 OD600 readings (one per well A1..H12) in
  row-major order (A1..A12, B1..B12, ..., H1..H12).
- The four optimisation conditions (strain x volume) are arranged as
  row-pairs of the 96-well plate (2 rows x 12 columns = 24 wells / condition):
      Rows A-B : BL21,           50 uL transformation
      Rows C-D : Rosetta-Gami,   50 uL
      Rows E-F : BL21,           25 uL
      Rows G-H : Rosetta-Gami,   25 uL
  Established 17 Dec 2026 from two independent constraints, after an earlier
  version had the two volumes the other way round:
  (i) Strain. Only the A-B / E-F comparison reproduces the published
      "two BL21 volumes did not differ" result (Holm-adjusted p = 0.244), so
      A-B and E-F are the BL21 conditions.
  (ii) Volume. The transformation gels read all 24 wells of a row-pair, while
      the PCR block here scores 18 of them (counted before the control column
      was excluded), so a gel count can never fall below
      the scored count. Rows C-D hold 13 scored positives but the 25 uL gel
      shows only 5 bands, which rules out C-D being 25 uL. The assignment above
      is the only one consistent with all four gel counts
      (25 uL: 16 BL21, 5 Rosetta-Gami; 50 uL: 14 BL21, 16 Rosetta-Gami).
  Note that OD600 does not track transformation success: Rosetta-Gami at 50 uL
  has the lowest overnight OD and the most correct clones. The earlier mapping
  was inferred from the OD pattern, which is why it was wrong.
- The 24 wells of each condition are flattened in row-major order
  (row1-col1..col12 then row2-col1..col12) to give the 24-column x-axis.

Panel C(ii) (cPCR and Sanger outcomes):
- Read from the PCR and SANGER blocks of the same CSV, which use the same
  plate layout as the OD block, so rows A-H map to conditions as above.
- Colony PCR is reported out of 22 sample wells per condition, scored lane by
  lane from the deposited gel images (see "Figure2C - colony PCR scored from
  gels.csv"); every well of the plate was run on a gel.
- Sanger is reported out of the 16 sample wells that were sequenced: the 2024
  SANGER block records nine of twelve plate columns, less the control column.
- Sanger calls are +, -, M (mutated) and C, which marks the control wells of
  plate column 7; controls take no part in any count.
- Nothing in this panel is hard-coded: every value is counted from the file.
"""

from pathlib import Path
import os
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

# ---------------------------------------------------------------------------
# Style
# ---------------------------------------------------------------------------
mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 10,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})

# Data: the per-well table deposited beside this script. It is a sequence-free
# extract; the original workbook is not deposited, as it carries peptide
# sequences, and its wide-format sheet is kept outside the deposit.
HERE = Path(__file__).resolve().parent
OD_CSV     = HERE / "Figure2C - OD600 per well.csv"
PCR_CSV    = HERE / "Figure2C - colony PCR per well.csv"
SANGER_CSV = HERE / "Figure2C - Sanger per well.csv"
OUT_DIR = HERE / "Figure2C - generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Plate column 7 is a control column (blank / pUC), not a transformation
# sample, so it is excluded from every count and statistic below. That leaves
# 22 sample wells per condition for OD600 and 16 scored wells for the screens.
# Panel C(i) still displays those wells, in grey and off the colour scale, so that
# a reader can see controls were run; panel E leaves them out entirely.
CONTROL_COLUMN = 7

# Panel C(i) keeps the control wells visible but off the OD600 scale, in grey.
CONTROL_GREY = "#bdbdbd"

# Labels match the plate-map panel and the figure legend exactly, so the two
# panels of Figure 2C name the same conditions the same way.
CONDITIONS = [
    ("BL21(DE3), 25 \u00b5L",      ["E", "F"]),
    ("Rosetta-gami 2, 25 \u00b5L", ["G", "H"]),
    ("BL21(DE3), 50 \u00b5L",      ["A", "B"]),
    ("Rosetta-gami 2, 50 \u00b5L", ["C", "D"]),
]

# ---------------------------------------------------------------------------
# Panel C(i) : OD600 heatmap
# ---------------------------------------------------------------------------
def _rows(path):
    """Return {well_id -> row} for one of the per-assay files."""
    import csv as _csv
    with path.open(newline="") as fh:
        return {r["plate_well"]: r for r in _csv.DictReader(fh)}


def load_od600():
    """Return dict {well_id (e.g. 'A1') -> OD600 float}."""
    return {w: float(r["od600"]) for w, r in _rows(OD_CSV).items() if r["od600"].strip()}


def build_heatmap_matrix(od):
    """Return (4 x 24 OD600 matrix, control mask) in condition order.

    All twelve plate columns of each row-pair are kept, so the panel shows the
    plate as it was read. The two control wells per condition (plate column 7)
    are flagged instead of dropped: they are drawn in grey, off the OD600
    colour scale, and take no part in the medians or in any statistic. They
    carry a different construct, so their absorbance is not a transformation
    outcome and cannot be read against the samples.
    """
    cols = list(range(1, 13))
    M = np.full((len(CONDITIONS), 2 * len(cols)), np.nan)
    is_control = np.zeros(M.shape, dtype=bool)
    for i, (_, rows) in enumerate(CONDITIONS):
        M[i, :] = [od.get(f"{r}{c}", np.nan) for r in rows for c in cols]
        is_control[i, :] = [c == CONTROL_COLUMN for r in rows for c in cols]
    if np.isnan(M[~is_control]).any():
        raise ValueError("a sample well has no OD600 reading in the deposited CSV")
    return M, is_control


def plot_panel_D():
    od = load_od600()
    M, is_control = build_heatmap_matrix(od)
    samples = np.where(is_control, np.nan, M)

    fig, ax = plt.subplots(figsize=(4.5, 2.6))
    cmap = plt.get_cmap("viridis").copy()
    cmap.set_bad(CONTROL_GREY)
    im = ax.imshow(np.ma.masked_where(is_control, M), aspect="auto",
                   cmap=cmap, vmin=0, vmax=np.nanmax(samples))
    ax.set_xticks(np.arange(24))
    ax.set_xticklabels([str(i + 1) for i in range(24)], fontsize=7)
    ax.set_yticks(np.arange(len(CONDITIONS)))
    ax.set_yticklabels([c[0] for c in CONDITIONS])
    ax.set_xlabel("Well number")
    ax.set_ylabel("Condition")
    ax.set_title("Transformation efficiency (OD600)")
    # subtle white gridlines between cells
    ax.set_xticks(np.arange(-0.5, 24, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(CONDITIONS), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=0.4)
    ax.tick_params(which="minor", length=0)
    ax.tick_params(which="major", length=3)

    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("OD600", rotation=90, labelpad=6)
    cbar.outline.set_visible(False)

    out = OUT_DIR / "fig2_panelCi_transformation.svg"
    plt.savefig(out, format="svg", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out}")
    ctrl_x = [int(j) + 1 for j in np.flatnonzero(is_control[0])]
    print(f"  Grey cells (controls, plate column {CONTROL_COLUMN}) at well "
          f"positions {ctrl_x} of 24")
    print(f"  Median OD600 per condition, controls excluded:")
    for i, (lab, _) in enumerate(CONDITIONS):
        print(f"    {lab:25s}  median={np.nanmedian(samples[i]):.3f}  "
              f"n_wells={int(np.sum(~np.isnan(samples[i])))}")


# ---------------------------------------------------------------------------
# Panel C(ii) : colony PCR (22 wells) and Sanger (16 wells) outcomes
# ---------------------------------------------------------------------------
def sanger_calls(rows_wanted):
    """Sanger calls for the sample wells of a row-pair, controls excluded.

    Plate columns 2, 6 and 10 were not sequenced and carry no call, so Sanger
    is reported out of 16 wells per condition.
    """
    return [r["sanger_call"].strip()
            for w, r in _rows(SANGER_CSV).items()
            if w[0] in rows_wanted and r["well_type"] == "sample" and r["sanger_call"].strip()]


def read_gel_calls():
    """Return {well -> call} from the gel-scoring column of the colony PCR file."""
    return {w: r["call_gel"].strip() for w, r in _rows(PCR_CSV).items()}


def panel_E_counts():
    """Counts per condition.

    Colony PCR comes from the gel scoring and covers all 22 sample wells of
    each row-pair, because every lane was run on the gel. Sanger comes from the
    2024 grid and covers the 16 sample wells that were sequenced. The two
    denominators differ because the two assays do, and the bars are drawn to
    their own totals rather than rescaled to a common one.
    """
    gel = read_gel_calls()
    cols = [c for c in range(1, 13) if c != CONTROL_COLUMN]
    out = []
    for label, rows in CONDITIONS:
        calls = [gel[f"{r}{c}"] for r in rows for c in cols]
        t = sanger_calls(rows)
        out.append(dict(
            label=label,
            n_pcr=len(calls), n_san=len(t),
            pcr_clear=calls.count("+"), pcr_faint=calls.count("f"),
            pcr_wrong=calls.count("x"), pcr_none=calls.count("-"),
            correct=t.count("+"), mutated=t.count("M"), no_result=t.count("-"),
        ))
    return out


def plot_panel_E():
    d = panel_E_counts()
    labels = [r["label"] for r in d]
    x = np.arange(len(labels))
    bw = 0.36

    # Percentages, each against its own denominator, and that denominator is
    # printed on the bar. Colony PCR is scored against every screened well;
    # Sanger against the wells actually read, because a well that was never
    # sequenced is not a failed sequence.
    #
    # Nothing absent is stacked into a bar. The earlier version carried a
    # "not sequenced" segment in the same near-white as "no band", so one
    # colour meant two different things and the legend could only name one
    # of them.
    #
    # Blue family: colony PCR, split by band strength. Orange: Sanger.
    # No hatching: matplotlib writes hatch fills as SVG <pattern> elements,
    # which Illustrator does not import, so the fill arrives empty. The
    # distinction is carried by lightness, which also survives greyscale.
    CLEAR, FAINT, ORANGE = "#2f5f8f", "#6f9ccb", "#d97a3e"
    box = dict(boxstyle="round,pad=0.12", facecolor="white",
               edgecolor="none", alpha=0.85)

    fig, ax = plt.subplots(figsize=(4.8, 3.1))
    for i, r in enumerate(d):
        n_pcr = r["n_pcr"]
        clear_pct = 100.0 * r["pcr_clear"] / n_pcr
        faint_pct = 100.0 * r["pcr_faint"] / n_pcr
        # Every well carrying a call was sequenced: the blanks sit only in
        # plate columns 2, 6 and 10, and sanger_calls() already drops them.
        # A "-" is a read that did not return the correct sequence, not an
        # absent one, so it belongs in the denominator.
        seq = r["correct"] + r["mutated"] + r["no_result"]
        san_pct = 100.0 * r["correct"] / seq if seq else 0.0

        ax.bar(x[i] - bw / 2, clear_pct, bw, color=CLEAR,
               edgecolor="black", linewidth=0.5,
               label="Colony PCR, clear band" if i == 0 else None)
        ax.bar(x[i] - bw / 2, faint_pct, bw, bottom=clear_pct, color=FAINT,
               edgecolor="black", linewidth=0.5,
               label="Colony PCR, faint band" if i == 0 else None)
        ax.bar(x[i] + bw / 2, san_pct, bw, color=ORANGE,
               edgecolor="black", linewidth=0.5,
               label="Sequence correct" if i == 0 else None)

        ax.text(x[i] - bw / 2, clear_pct + faint_pct + 1.8,
                f"{r['pcr_clear'] + r['pcr_faint']}/{n_pcr}",
                ha="center", va="bottom", fontsize=7, bbox=box, zorder=5)
        ax.text(x[i] + bw / 2, san_pct + 1.8, f"{r['correct']}/{seq}",
                ha="center", va="bottom", fontsize=7, bbox=box, zorder=5)

    n_wrong = sum(r["pcr_wrong"] for r in d)
    n_mut = sum(r["mutated"] for r in d)

    ax.set_ylim(0, 116)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("Pass rate (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=20, ha="right")
    ax.set_title("Rosetta-gami 2 needs the higher cell volume; BL21 does not")
    ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#bbb", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.34),
              ncol=3, fontsize=7)
    # The basis of each percentage, and what counts as a failure, belong in
    # the figure caption rather than on the panel: set small enough to fit
    # under the legend they are unreadable at column width, and they collide
    # with it. The n/N on every bar carries the denominators here.
    print(f"    caption needs: wrong-size bands n={n_wrong}, mutated n={n_mut}")

    out = OUT_DIR / "fig2_panelCii_passrates.svg"
    plt.savefig(out, format="svg", bbox_inches="tight")
    plt.savefig(out.with_suffix(".png"), format="png", dpi=400, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out}")
    for r in d:
        seq = r["correct"] + r["mutated"] + r["no_result"]
        pas = r["pcr_clear"] + r["pcr_faint"]
        print(f"    {r['label']:22s} colony PCR {pas}/{r['n_pcr']} = {100*pas/r['n_pcr']:.0f}%"
              f"  (clear {r['pcr_clear']}, faint {r['pcr_faint']}, wrong size {r['pcr_wrong']})"
              f"   Sanger {r['correct']}/{seq} = {100*r['correct']/seq if seq else 0:.0f}%"
              f"  (mutated {r['mutated']}, no correct sequence {r['no_result']})")


if __name__ == "__main__":
    plot_panel_D()
    plot_panel_E()
