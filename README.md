# A scalable recombinant pipeline for disulphide-stapled peptides — code and data

This repository accompanies the manuscript *"A scalable recombinant pipeline for
disulphide-stapled peptides validated across diverse target classes"*
(Flores Bueso, Gökçe-Alpkılıç, Jeung, Rettie, Li, Tangney, Baker & Bhardwaj). It contains the
analysis code and the sequence-free source data needed to reproduce the methods
and figures.

## What this pipeline does
A 96-well-compatible recombinant workflow for disulphide-stapled cyclic peptides:
automated primer design (reverse-translation and codon optimisation, IVA primer
assembly), qPCR-monitored cloning, periplasmic secretion and sodium-deoxycholate
lysis, IMAC purification, size-exclusion chromatography (SEC) yield analysis, and
an Ellman's free-thiol read-out for disulphide-staple quality control.

## Contents
- `code/` — analysis notebooks and figure scripts
  - `1_primer_design.ipynb` — reverse-translation, DNA-Chisel constraint
    optimisation, and IVA primer-pair assembly (fixed 3' adapter tail +
    peptide-encoding extension + variable 5' homology block)
  - `2_cloning_qc.ipynb` — in-silico assembly/ORF check of the IVA product
  - `3_sec_analysis.ipynb` — SEC trace alignment, per-well mapping, yield
    integration, and average-linkage hierarchical clustering (Figure 4)
  - `data/Figure5 - source data/ellmans raw/5_ellmans_analysis.ipynb` — Ellman's assay standard curve and free-thiol
    quantification (Figure 5). It sits beside the raw plate-reader data it
    reads. There is no notebook 4: the deposit briefly carried this same
    analysis twice, and the duplicate under `code/` was removed.
  - `REPRODUCE_figure4_SEC.md` — how to run notebook 3 for full reproduction
  - `figure_scripts/` — scripts that draw the figure panels (transparency only;
    see `figure_scripts/README.md` for which panels are final vs superseded)
- `construct/` — the expression construct designed for this work:
  `YFB001_pET24b_His6-SUMO-linker-ccdB.fasta` (His6–SUMO–linker–ccdB in a
  pET-24b(+) backbone; the ccdB cassette is replaced by the peptide-encoding
  sequence during IVA cloning)
- `data/` — sequence-free source data, organised by figure:
  `Figure2 - source data/` (cloning gels, qPCR traces, transformation OD),
  `Figure3 - source data/` (secretion densitometry),
  `Figure4 - source data/` (SEC yield table, keyed by design ID/target),
  `Figure5 - source data/` (Ellman's data + merged SEC/Ellman table),
  `Figure6 - source data/` (SPR sensorgrams for the representative Figure 6 designs; measured + 1:1 global fit),
  `Figure3 figure supplement 1 - source data/` (DOC vs sucrose lysis gels),
  `Figure3 figure supplement 2 - source data/` (secretion-signal temperature series). Several
  folders carry their own README.
- `protocols/` — step-by-step wet-lab protocols (IVA cloning, expression &
  purification, Ellman's free-thiol assay); see `protocols/README.md`. The Figure 3B
  densitometry method is in `data/Figure3 - source data/Figure3B - densitometry method.md`.
- `examples/example_peptides.fasta` — a small **synthetic** example input
- `figures/` — the published Figure 1–6 as rendered (anonymised), so the source
  data and scripts can be checked against what the paper shows
- `requirements.txt` — Python dependencies (tested on Python 3.10)

## Running the pipeline
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd code && jupyter notebook
```
Run the notebooks in order; intermediate/derived files are written to
`code/outputs/` (created on first run).

- **Notebooks 1, 2 and 5 run end-to-end as shipped.** Notebook 1 reads the
  synthetic `examples/example_peptides.fasta` and writes `pcr_input.csv`;
  notebook 2 consumes that plus the `construct/` plasmid to simulate the
  assembly and translate the His6–SUMO–peptide ORF; notebook 5 reads the
  Ellman's data in `data/Figure5 - source data/ellmans raw/` and reproduces the
  standard curve and free-thiol table. The constant IVA adapter / primer-binding
  / T7 / RBS sequences these notebooks use are part of the **public construct
  backbone** in `construct/` — no peptide design sequences are involved.
- **Figure 4 regenerates directly from the deposit.** `data/Figure4 - source data/Figure4ABC and figure supplement 1 - figure generation.py` reads the anonymised, sequence-free
  `data/Figure4 - source data/Figure4A - SEC traces REDACTED.h5` (per-well SEC
  traces + yields) and redraws Figure 4 A-C, plus Figure 4—figure supplement 1 (MW vs retention), with no external inputs. **Notebook 3** documents
  the upstream step that produced those traces from raw HPLC chromatograms, using the
  third-party SAPP_DMX engine (github.com/bwicky/SAPP_DMX) plus raw traces and a column
  calibration; that step, not the figure, is what needs external inputs. See
  `code/REPRODUCE_figure4_SEC.md`.
- **Figure 6 (SPR) regenerates directly from the deposit.** `code/figure_scripts/regenerate_figure6_SPR.py` reads the single-cycle-kinetics sensorgrams in `data/Figure6 - source data/` (one tab-delimited file per panel: measured response and global 1:1 fit) and redraws the Figure 6 panels. No external inputs or withheld sequences are required.

## Important notes on scope
- **Designed peptide sequences are not included.** The peptide amino-acid
  sequences and the FASTA/eBlock inputs that encode them are intellectual
  property and have been withheld. The notebooks run on the synthetic example;
  users supply their own sequences. Derived source-data tables are keyed by
  de-identified design ID (sequence columns removed — see the per-figure READMEs).
- **The construct backbone sequence is shared** (see `construct/`); it contains
  no peptide designs.
- **Binding-target names are anonymised** (Target 1–Target 9) throughout the code
  and data.

## Licence
Licensed **by kind, not by directory**: all code in this deposit (every `.py`
and `.ipynb` file, wherever it sits) is under the **MIT License** (`LICENSE-MIT.txt`); all other material — the `data/`, `construct/`, `protocols/`, `examples/` and `figures/` directories and the documentation — is under **CC BY 4.0** (`LICENSE-DATA-CC-BY-4.0.txt`). The MIT licence covers only the code **in this deposit**; the third-party **SAPP_DMX** package (github.com/bwicky/SAPP_DMX), which notebook 3 imports, is not redistributed here and is governed by its own licence.
## Acknowledgements
Notebook 3 (SEC analysis) is built on top of **SAPP_DMX** by **Basile Wicky**
(Institute for Protein Design) — https://github.com/bwicky/SAPP_DMX — which
provides the SEC chromatogram parsing, column calibration and fraction-pooling
routines (`wetlab_utils`, `SEC_pool_and_norm`). That code is not redistributed
here; please cite SAPP_DMX if you use notebook 3.

## AI assistance
The analysis/figure-generation code and the packaging of this deposit were
prepared with assistance from an AI tool (Claude, Anthropic); the raw experimental
data were generated by the authors in the laboratory. See `AI_ASSISTANCE.md` for a
full disclosure, including representative prompts, for reproducibility.

## Citation
If you use this pipeline, please cite the manuscript and this deposit
(this version, DOI: [10.5281/zenodo.25358854](https://doi.org/10.5281/zenodo.25358854); all versions: [10.5281/zenodo.21441296](https://doi.org/10.5281/zenodo.21441296); see
`CITATION.cff`), and cite **SAPP_DMX** (above) if you use the SEC analysis.

## Version history
- v4 (2026-12-17): source data reorganised to match the figure and figure-supplement
  structure of the manuscript, one folder per item with a README in each; Figure 2C rebuilt
  as three per-well tables, one per assay, with colony PCR scored from every gel lane and the
  control wells excluded from all counts; smaller redacted Figure 4A HDF5 carrying the columns
  the figure script reads; His-tag westerns added as Figure 3-figure supplement 3 with their
  raw instrument acquisitions; densitometry method replaced by a document describing what the
  deposited script does; all scripts re-pointed and verified to run from the deposited files.
- v3 (2026-09-29): added Figure 6 SPR source data (`data/Figure6 - source data/`); wording clean-up.
- v1.1.0: initial public release.
