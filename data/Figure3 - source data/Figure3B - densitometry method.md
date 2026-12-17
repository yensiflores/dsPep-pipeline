# Figure 3B densitometry: product band as a percentage of total lane signal

This document describes the image analysis behind Figure 3B. The method is implemented in
`Figure3B - densitometry analysis.py`, which runs with no arguments and reproduces the deposited
table `Figure3B - densitometry pct of total lane.csv`.

## What is measured

For each lane, the recombinant product band is expressed as a percentage of the total
integrated signal of that lane. The measure is a within-lane proportion. It is therefore
independent of how much total protein was loaded, and no reference band or external standard
is required.

## Input

Two files are required: the flattened montage of the four temperature-screen gels,
`Figure3 figure supplement 2 - assembled montage.png`, which sits in the figure supplement 2
folder, and `Figure3B - densitometry box coordinates.json` beside this document, which holds the
pixel coordinates of the product-band boxes together with the montage dimensions. Box coordinates were placed by hand on
the montage and are deposited so that the measurement can be repeated exactly.

## Procedure

The montage is read as RGB and converted to greyscale as 0.299R + 0.587G + 0.114B.

Annotation pixels are excluded from all integration. Red box strokes are identified as
R > 130 with G < 95 and B < 95; blue lane labels as B > 130 with R < 110, G < 130 and B − R > 30.
Pixels meeting either condition are set to zero signal.

Each product box spans one design pair. The box is divided at its horizontal midpoint into a
left and a right sample lane, and the two lanes are assigned to the two secretion signals
carried on that gel.

For each lane, background is estimated as the 85th percentile of greyscale values over the full
height of that lane's column, from the top to the bottom of its gel, with annotation pixels
excluded. Net signal is the background minus the greyscale value, clipped at zero, so that
darker pixels carry larger values.

Net signal is then integrated twice for each lane: over the product box, and over the full lane
column. The reported value is 100 × (product-box integral) ÷ (lane-column integral).

Gel boundaries within the montage are taken from the image placement of the assembling SVG.
Temperature blocks run left to right in the order 37, 25 and 16 °C, with four designs per block.

## Output

`Figure3B - densitometry pct of total lane.csv`, with columns `gel`, `signal`, `temp_C`, `design` and
`pct_of_total_lane`. Each secretion signal contributes n = 4 designs per temperature. The
no-signal control gel carries the same construct in both lanes of each pair and therefore
contributes two rows per design.

## Reproduction

The script writes to `Figure3B - densitometry regenerated.csv` so that a reproduction run
never overwrites the deposited table. The regenerated table is byte-for-byte identical to the
deposited one.

## Limitations

The measurement is made on the assembled montage rather than on the original gel scans. The
montage is lossless PNG, but any rescaling applied during assembly is inherited by the
measurement.

Band boxes were placed by hand. Automated lane detection was attempted and did not resolve the
24 unevenly spaced lanes on these scans reliably; hand placement is the reason the coordinates
are deposited rather than recomputed.

Each design was measured once per signal and temperature. The spread reported in Figure 3B
therefore describes variation between four distinct designs, not repeated measurement of one
design, and the statistical test applied to it treats the designs as blocks.

The percentage is a composition measure. A lane in which the host background is reduced will
show a higher product percentage at unchanged absolute product, so the values support
comparison of conditions within the panel and do not estimate absolute yield. Absolute yield is
reported separately in Figure 4 from A280 and size-exclusion integration.
