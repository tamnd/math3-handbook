"""S22, Chapter 7, fig:lsl-residuals (04-lsl-fit.md).

The residual plots of the sets I and II of Anscombe (1973) for their common line y = 3 + 0.5x. The residuals of set I
scatter about 0 with no pattern; the residuals of set II follow an arch.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import ANSCOMBE, lsq

SETS = []
for xs, ys in ANSCOMBE[:2]:
    b, a = lsq(xs, ys)
    res = [y - a - b * x for x, y in zip(xs, ys)]
    assert abs(sum(res)) < 1e-9 and max(abs(e) for e in res) < 2
    SETS.append((xs, res))
SY = 0.6


@figure("s22-lsl-residuals", size=(FULL, 1.6), panels=2, share=False, aspect="auto", alt="Two residual plots with x across from 4 to 14 and the residual up from -2 to 2. (a) Set I: the points scatter above and below the zero line with no pattern. (b) Set II: the points form an arch, below zero at both ends and above zero in the middle.")
def residuals(*panels):
    for c, (xs, res), name in zip(panels, SETS, ("set I", "set II")):
        c.axes(3, 15, -2.3 * SY, 2.3 * SY, xlabel="x", ylabel="", xticks=[4, 6, 8, 10, 12, 14],
               yticks=[SY * v for v in (-2, -1, 1, 2)], yticklabels=["-2", "-1", "1", "2"], origin=(3, 0), zero="")
        for x, e in zip(xs, res):
            c.point((x, SY * e), r=1.6)
        c.caption = name
