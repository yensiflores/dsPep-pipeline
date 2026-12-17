# Figure 2C — source data

Three files, one per assay. Each has 96 rows, one per plate well, and shares the columns
`plate_well`, `condition`, `well_type` and `design`.

| File | Holds |
|---|---|
| `Figure2C - OD600 per well.csv` | overnight OD600, all 96 wells |
| `Figure2C - colony PCR per well.csv` | colony PCR calls |
| `Figure2C - Sanger per well.csv` | sequencing calls |

## Conditions

Each condition occupies a row-pair of the plate:

| Rows | Condition |
|---|---|
| A / B | BL21(DE3), 50 µL competent cells |
| C / D | Rosetta-gami 2, 50 µL |
| E / F | BL21(DE3), 25 µL |
| G / H | Rosetta-gami 2, 25 µL |

## Controls

Plate column 7 holds the controls — eight wells, marked `well_type = control`. They carry a
different construct and are excluded from every count and statistic.

## Colony PCR

Two call columns:

- `call_2024_bench` — recorded at the bench. Nine of the twelve plate columns were screened, so
  columns 2, 6 and 10 are blank.
- `call_2026_gel` — scored from the gel images in `../cloning_gels/`, which carry every lane:
  `+` clear band, `f` faint band, `x` band at the wrong size, `-` no band. `band_note` carries
  any remark on an individual lane.

The figure uses `call_2026_gel`, giving **22 sample wells per condition**, because every well
was run on a gel.

## Sanger

`sanger_call` carries the codes used on the original sheet:

| Code | Meaning |
|---|---|
| `+` | sequence correct |
| `M` | the expected design, carrying a mutation |
| `C` | control |
| `-` | not sequenced |
| blank | well not screened |

Calls were made by reading each trace against the peptide sequence expected for that well. The
traces themselves are not deposited: a read of the insert carries the DNA encoding the peptide,
which is withheld under the third-party restriction stated in the manuscript.

**16 sample wells per condition.** `C` marks the eight wells of plate column 7. Those wells
carry a different construct, so there is no expected design sequence to read them against and
they carry no sequencing outcome. Among the sample wells, one carries `M`.

Controls are excluded from every count.

## Scripts

`Figure2Ci and 2Cii - figure generation.py` draws both panels of Figure 2C.
`Figure2C - plate map generation.py` draws the plate-layout panel.

Both read only the three files above and write into a `Figure2C - generated/` folder they create.
