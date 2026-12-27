"""C7, Chapter 10, fig:lpro-coins. The two bounds for a clause with k literals and their mean.

The program checks that the mean is exactly 3/4 for k = 1 and k = 2 and above 3/4 for k = 3 to 8, and that the second
bound stays above 1 - 1/e."""

import math
from fractions import Fraction as Q

from mhb.figlib import WIDE, figure

KS = range(1, 9)
FAIR = {k: 1 - Q(1, 2**k) for k in KS}
PROGRAM = {k: 1 - (1 - Q(1, k)) ** k for k in KS}
MEAN = {k: (FAIR[k] + PROGRAM[k]) / 2 for k in KS}
assert MEAN[1] == MEAN[2] == Q(3, 4) and all(MEAN[k] > Q(3, 4) for k in KS if k > 2)
assert all(PROGRAM[k] > 1 - 1 / math.e for k in KS)
assert [f"{float(MEAN[k]):.4f}" for k in range(3, 6)] == ["0.7894", "0.8105", "0.8205"]

ALT = ("A plot with k from 1 to 8 and values from 0.5 to 1. The dashed line with squares starts at 0.5 for k = 1, has 0.75 "
       "for k = 2 and goes up to 0.996 for k = 8. The dotted line with triangles starts at 1, has 0.75 for k = 2 and goes "
       "down to 0.656 for k = 8. The solid line with circles has 0.75 for k = 1 and k = 2 and goes up to 0.826 for k = 8. "
       "A thin horizontal line is at 3/4.")


@figure("c7-lpro-coins", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def coins(c):
    c.view(0.3, 10.2, 0.44, 1.07)
    c.axes(1, 8, 0.5, 1, xlabel="k", ylabel="", origin=(0.7, 0.5), zero="", xticks=list(KS), yticks=[0.5, 0.75, 1],
           yticklabels=[r"\frac12", r"\frac34", "1"], over=0.0)
    c.segment((0.7, 0.75), (8, 0.75), color="muted", width=0.5)
    sx, sy = 0.085, 0.0085
    for name, D, col, dash in (("fair coin", FAIR, "series2", "dashed"), ("both", MEAN, "series1", "solid"),
                               ("program", PROGRAM, "series3", "dotted")):
        pts = [(k, float(D[k])) for k in KS]
        c.polyline(pts, color=col, width=1.2, dash=dash)
        for x, y in pts:
            if name == "both":
                c.point((x, y), color=col, r=2.0)
            elif name == "program":
                c.polygon([(x - sx, y - sy), (x + sx, y - sy), (x, y + 1.3 * sy)], fill=col, color=col, width=0.4)
            else:
                c.polygon([(x - sx, y - sy), (x + sx, y - sy), (x + sx, y + sy), (x - sx, y + sy)], fill=col,
                          color=col, width=0.4)
        c.text(pts[-1], name if name != "both" else "mean", pos="right", color=col, gap=5)
