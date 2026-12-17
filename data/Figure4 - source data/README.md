# Figure 4 — source data

## Files

| File | What it is |
|---|---|
| `Figure4A - SEC traces REDACTED.h5` | Full size-exclusion chromatography traces for all 60 designs. This is the data behind panel A; the CSV holds summary columns only and cannot reproduce the traces. |
| `Figure4ABC - SEC traces and yield REDACTED.csv` | One row per design: SEC metrics, yield, MW, retention, aggregation state. |
| `Figure4ABC and figure supplement 1 - figure generation.py` | Draws panels A, B and C and Figure 4—figure supplement 1. Run it with no arguments from this folder. |

All 60 tested designs are included. 

## Redaction

Peptide and DNA sequences are withheld: the columns `Peptide`,
`tagged_peptide`, `eblock`, `ORF` and `exp_prod` are removed from both files.
De-identified design IDs are kept, so every row can still be followed across
the figures.

Binding-target names are anonymised as `Target 1` to `Target 9`, and the design
identifiers in the `Name` column are de-identified to the form `TargetN_NN`.

Sequence-**derived** aggregate descriptors are kept, because they characterise
the library and the yield and concentration calculations rest on them:
`Peptide_length`, `tagged_peptide_length`, `nAA`, `protomer_MW`, `MW`,
`aliphatic_idx`, `e280`, `e205`, `OD280`, `OD205`, `nC` (cysteine count),
`charge@7.4`, `pI`. None of these allows a sequence to be reconstructed.
