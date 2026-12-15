"""S13, Chapter 2, fig:dph-widths. The same 30 heights with three widths of interval: (a) 2 cm, too narrow, the
bars jump up and down; (b) 5 cm, the shape shows; (c) 20 cm, too wide, the shape is lost."""

from mhb.figlib import FULL, figure
from _s13 import bin_counts, histogram, plane
from dph_data import HEIGHTS

PANELS = [("(a) 2 cm", list(range(134, 174, 2))), ("(b) 5 cm", list(range(135, 180, 5))),
          ("(c) 20 cm", [120, 140, 160, 180])]


@figure("s13-dph-widths", size=(FULL, 1.9), alt="Three histograms of the same 30 heights. (a) Intervals of 2 cm: many thin bars of heights 0 to 4 that go up and down. (b) Intervals of 5 cm: the bars rise to a peak at 150 to 155 cm and fall. (c) Intervals of 20 cm: three wide bars of 2, 22 and 6.")
def widths(c):
    for i, (name, edges) in enumerate(PANELS):
        counts = bin_counts(HEIGHTS, edges)
        lo, hi = edges[0], edges[-1]
        ymax = 24 if i == 2 else 9
        P = plane(c, lo, hi, 0, ymax, ux=1.45 / (hi - lo), uy=1.05 / ymax, xstep=hi - lo, ystep=ymax,
                  names=("", ""), grid=False, numbers=False, at=(i * 1.85, 0))
        assert histogram(c, P, edges, counts) == 30
        c.label(P((lo, 0)), str(lo), pos="below", size="scriptsize", gap=2)
        c.label(P((hi, 0)), str(hi), pos="below", size="scriptsize", gap=2)
        c.label(P((lo, max(counts))), str(max(counts)), pos="left", size="scriptsize", gap=2)
        c.text(P(((lo + hi) / 2, 0)), name, pos="below", size="footnotesize", gap=11)
    assert bin_counts(HEIGHTS, PANELS[2][1]) == [2, 22, 6]
