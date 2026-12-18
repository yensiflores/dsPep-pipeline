# Figure 6 — Source Data: Surface plasmon resonance (SPR)

Single-cycle-kinetics SPR sensorgrams for the representative designs shown in
Figure 6 (exported from Biacore Insight). One file per panel; tab-delimited .txt.

## Files
| File | Panel | Design | Format |
|------|-------|--------|--------|
| `Figure6A - T5-D1 SUMO construct.txt`  | 6A | Target 5, design 1 | recombinant His6–SUMO-tagged construct |
| `Figure6A - T5-D1 peptide.txt`         | 6A | Target 5, design 1 | peptide-only form |
| `Figure6A - T5-D1 linear control.txt`  | 6A | Target 5, design 1 | unconstrained linear peptide (negative control) |
| `Figure6B - T3-D1 SUMO construct.txt`  | 6B | Target 3, design 1 | recombinant His6–SUMO-tagged construct |
| `Figure6B - T3-D1 peptide.txt`         | 6B | Target 3, design 1 | peptide-only form |
| `Figure6C - T3-D2 SUMO construct.txt`  | 6C | Target 3, design 2 | recombinant His6–SUMO-tagged construct (matched non-binder) |
| `Figure6C - T3-D2 peptide.txt`         | 6C | Target 3, design 2 | peptide-only form (matched non-binder) |

`Figure6ABC - figure generation.py` sits beside these files and draws all three
panels; run it with no arguments from this folder. The panel titles in Figure 6
are the anonymised design codes (`T5-D1-sumo` and so on), which the script maps
to the file names above. Its output goes to `Figure6 - generated/`, so a
reproduction run never overwrites the deposited traces.

## Column format (each file)
Tab-separated, four columns:
1. Measured_X — time (s)
2. Measured_Y — measured response (RU)
3. Fitted_X — time (s) for the fitted trace
4. Fitted_Y — global 1:1 fit response (RU)

The header row records run / channel / flow-cell / cycle and the injected
analyte concentration series (single-cycle kinetics).

## Anonymisation
Binding targets are de-identified as Target 3 / Target 5, and design identifiers
are anonymised (T{target}-D{design}). No target names or peptide sequences appear
in the file names or contents.

## Method
Single-cycle-kinetics SPR with a 1:1 binding fit; each file's header lists that
run's analyte concentration series. Instrument, buffer, capture and fitting
details are given in the Methods of the associated manuscript (in preparation).
