# Source data

One folder per eLife upload item. Folder names match the labels used on submission; file names
say which figure and which panel.

| Folder | Upload label |
|---|---|
| `Figure2 - source data/` | Figure 2—source data 1 |
| `Figure3 - source data/` | Figure 3—source data 1 |
| `Figure3 figure supplement 1 - source data/` | Figure 3—figure supplement 1—source data 1 |
| `Figure3 figure supplement 2 - source data/` | Figure 3—figure supplement 2—source data 1 |
| `Figure3 figure supplement 3 - source data/` | Figure 3—figure supplement 3—source data 1 |
| `Figure4 - source data/` | Figure 4—source data 1 |
| `Figure4 figure supplement 1 - source data/` | drawn from Figure 4's data; see its README |
| `Figure5 - source data/` | Figure 5—source data 1 |
| `Figure5 figure supplement 1 - source data/` | Figure 5—figure supplement 1—source data 1 |
| `Figure6 - source data/` | Figure 6—source data 1 |

Each folder holds the deposited inputs, the script that draws the panel where there is one, and
a README describing both. Files a script writes when it runs are not deposited; each script
creates its own output folder.

## Scripts

Every script runs from the deposited files with no arguments, and resolves its inputs relative
to its own location.

| Script | Produces |
|---|---|
| `Figure2 - source data/.../Figure2Ci and 2Cii - figure generation.py` | both Figure 2C panels |
| `Figure2 - source data/.../Figure2C - plate map generation.py` | the plate-layout panel |
| `Figure3 - source data/Figure3B - densitometry analysis.py` | the Figure 3B densitometry table |
| `Figure4 - source data/Figure4ABC and figure supplement 1 - figure generation.py` | Figure 4 panels A, B and C, and figure supplement 1 |
| `Figure5 - source data/Figure5B - merge SEC and Ellman.py` | the merged SEC and Ellman table |
| `Figure5 - source data/Figure5AB - figure generation.py` | Figure 5 panels A and B, and figure supplement 1 |
| `code/figure_scripts/regenerate_figure6_SPR.py` | all three Figure 6 panels, from `Figure6 - source data/` |

Dependencies beyond numpy, pandas and matplotlib: `fastcluster`, `pytables`, `scipy`, `seaborn`.

## Figure 2C

The screen data sits in three files, one per assay — OD600, colony PCR and Sanger — each with
one row per plate well. Both panels are generated from them.

Colony PCR is reported out of **22 sample wells** per condition and Sanger out of **16**. The
denominators differ because the assays do: every well was run on a gel, while nine of the twelve
plate columns were sequenced. Plate column 7 holds controls and is excluded from both. This is specified in source_data_figure2_transformation gels_annotated.png

## Redaction

Peptide and DNA sequences are withheld under the third-party restriction stated in the
manuscript. Three inputs are therefore not deposited:

| Not deposited | Why |
|---|---|
| The transformation screen workbook behind Figure 2C | carries 77 peptide sequences |
| The Sanger traces behind the Figure 2C sequencing calls | a read of the insert carries the DNA encoding the peptide |
| The working HDF5 behind Figure 4A | carries peptide and DNA sequence columns, and the binding-target names |

What stands in their place:

**The three Figure 2C screen files** are sequence-free extracts of that workbook. The 96 OD600
readings and all 144 bench screen calls match it exactly. The sequencing calls are the outcome
per well, read from the traces.

**`Figure4A - SEC traces REDACTED.h5`** carries the eleven columns the figure script reads:
`well_ID`, `Name`, `vol`, `Abs`, `vol_light`, `Abs_light`, `Abs_norm_light`, `tot_yield`,
`conc_uM`, `MW` and `main_peak_norm_retention`. The withheld columns `Peptide`,
`tagged_peptide`, `eblock` and `ORF` are absent, and the binding targets in `Name` are
anonymised to the form `TargetN_NN`. The file contains no peptide sequence, no DNA sequence and
no real target name.

Sequence-derived aggregate descriptors are retained in the Figure 4 table, because the yield and
concentration calculations rest on them. None permits a sequence to be reconstructed.
