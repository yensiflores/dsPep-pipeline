# Figure 5 — source data

## Files

| File | What it is |
|---|---|
| `Figure5AB - SEC and Ellman merged.csv` | The merged table the panels are drawn from: SEC metrics joined to the Ellman free-cysteine measurements. |
| `Figure5B - merge SEC and Ellman.py` | Builds that merged table from the Figure 4 SEC table and the Ellman unknowns. Reproduces the deposited CSV exactly. |
| `Figure5AB - figure generation.py` | Draws Figure 5, panels A and B. This is the script that produced the published figure. |
| `Figure5 figure supplement 1 - standard curve generation.py` | Draws the L-cysteine standard curve of Figure 5—figure supplement 1. |
| `ellmans raw/` | The assay as it was run: the plate-reader workbook, the plate layout, the cysteine standards, the standard and unknown outputs, and the analysis notebook `5_ellmans_analysis.ipynb`. |

## Order to run them

`5_ellmans_analysis.ipynb` is the only Ellman's notebook in the deposit. It reads the
plate-reader workbook, the layout and the cysteine standards from the folder it sits in,
and writes its outputs to `ellmans raw/outputs/`.

1. `5_ellmans_analysis.ipynb` in `ellmans raw/` turns the raw plate-reader
   workbook into `Fig5_standards_output.csv` and `Fig5_unknowns_output.csv`.
2. `Figure5B - merge SEC and Ellman.py` joins the unknowns to the SEC table in
   `../Figure4 - source data/` and writes the merged CSV.
3. `Figure5AB - figure generation.py` draws Figure 5 from the merged CSV, and
   `Figure5 figure supplement 1 - standard curve generation.py` draws the standard curve
   from the Ellman standards.

Each script resolves its inputs relative to its own location, so the folder can
be moved as a whole.

## Redaction

The peptide sequence column is removed from the merged table. Design
identifiers and target anonymisation follow the same scheme as Figure 4; see
the README in `../Figure4 - source data/`. No sequences appear in the Ellman
raw data.
