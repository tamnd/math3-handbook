"""N11, Chapter 2, fig:esm-map. The spaces W^{k,p} on R^3 as points (1/p, k).

One step of the embedding theorem goes from (1/p, k) to (1/p - 1/3, k - 1), parallel to the line k = 3/p. The program checks
this for the two arrows, H^1 -> L^6 and H^3 -> W^{2,6}, and that k - 3/p stays the same.
"""

from mhb.figlib import WIDE, figure

N = 3
ARROWS = [((1 / 2, 1), (1 / 6, 0)), ((1 / 2, 3), (1 / 6, 2))]
for (s, k), (t, j) in ARROWS:
    assert abs(t - (s - 1 / N)) < 1e-12 and j == k - 1
    assert abs((k - N * s) - (j - N * t)) < 1e-12

ALT = ("A coordinate plane with 1/p on the horizontal axis and k on the vertical axis. The line k = 3/p goes from the origin "
       "to the point (1, 3). The region above it and the region below it have different tints. An arrow in the lower "
       "region goes from (1/2, 1) to (1/6, 0), and an arrow in the upper region goes from (1/2, 3) to (1/6, 2). Both are "
       "parallel to the line.")


@figure("n11-esm-map", size=(WIDE * 0.94, 2.7), aspect="auto", alt=ALT)
def draw(c):
    c.polygon([(0, 0), (1, 3), (1, 3.3), (0, 3.3)], fill="accent!14", color="accent!14", width=0.2, layer=0)
    c.polygon([(0, 0), (1, 3), (1, 0)], fill="ink!8", color="ink!8", width=0.2, layer=0)
    c.axes(0, 1.05, 0, 3.3, xlabel=r"\frac1p", ylabel="k", xticks=[1 / 6, 1 / 2, 1], yticks=[1, 2, 3],
           xticklabels=[r"\frac16", r"\frac12", "1"], over=0.05)
    c.segment((0, 0), (1, 3), color="ink", width=1.3)
    c.label((0.86, 2.58), r"k = \frac3p", pos="below right", size="footnotesize", gap=2)
    for p, q in ARROWS:
        c.arrow(p, q, color="accent", width=1.1)
        c.point(p, color="ink", r=2)
        c.point(q, color="ink", r=2)
    c.label((1 / 2, 1), "H^1", pos="right", size="footnotesize", gap=4)
    c.label((1 / 6, 0), "L^6", pos="above left", size="footnotesize", gap=3)
    c.label((1 / 2, 3), "H^3", pos="right", size="footnotesize", gap=4)
    c.label((1 / 6, 2), "W^{2,6}", pos="left", size="footnotesize", gap=4)
    c.label((0.76, 0.75), "L^q", pos="center")
    c.label((0.3, 1.55), r"C^{m,\gamma}", pos="center")
