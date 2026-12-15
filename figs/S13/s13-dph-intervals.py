"""S13, Chapter 2, fig:dph-intervals. The 30 heights as dots on a strip, cut into intervals of 5 cm. Each
interval includes its left end and not its right end, so a height of 150 cm goes into the interval from 150 to
155."""

from mhb.figlib import FULL, figure
from _s13 import axis, bin_counts, dotplot, nf
from dph_data import COUNTS5, EDGES5, HEIGHTS


@figure("s13-dph-intervals", size=(FULL, 1.6), alt="A scale from 135 to 175 cm with a dot plot of the 30 heights. Dashed vertical lines cut the scale at every 5 cm. Above each interval its count is written: 2, 3, 7, 8, 4, 3, 2 and 1.")
def intervals(c):
    assert bin_counts(HEIGHTS, EDGES5) == COUNTS5
    X = axis(c, 135, 175, ux=0.125, step=1, every=5, name="height in cm")
    dotplot(c, HEIGHTS, X, gap=0.12, r=1.4)
    for e in EDGES5:
        c.path([(X(e), 0), (X(e), 0.45)], color="muted", width=0.6, dash="dashed")
    for i, n in enumerate(COUNTS5):
        c.label(((X(EDGES5[i]) + X(EDGES5[i + 1])) / 2, 0.45), nf(n), pos="above", size="scriptsize", gap=1.5,
                color="accent")
