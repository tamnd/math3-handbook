"""N24, Chapter 5, fig:layr-corner. The kernel of K at a corner of the unit square.

For x = (u, 0) and y = (0, v) the outer normal at y is (-1, 0), and -k(x, y) = u/(2 pi (u^2 + v^2)). The integral over the
side 0 <= v <= 1 is the angle arctan(1/u) over 2 pi. The program checks the areas .189, .219 and .234.
"""

import math

from mhb.figlib import FULL, figure

U = (0.4, 0.2, 0.1)


def k(u, v):
    return u / (2 * math.pi * (u * u + v * v))


for _u, _a in zip(U, (0.189, 0.219, 0.234)):
    _s = sum(k(_u, (j + 0.5) / 4000) for j in range(4000)) / 4000
    assert abs(_s - math.atan(1 / _u) / (2 * math.pi)) < 1e-6 and abs(_s - _a) < 5e-4

ALT = ("Left: a square with the corner 0 at the lower left. A dot x is on the lower side near the corner. A "
       "segment goes from x to the upper end of the left side, and the angle between it and the lower side is "
       "marked. A dot y is on the left side. Right: three falling curves over v from 0 to 1. For u = 0.4 the curve "
       "starts at 0.4 and falls slowly. For u = 0.2 it starts at 0.8. For u = 0.1 it starts at 1.6 and falls fast.")


@figure("n24-layr-corner", size=(FULL * 0.98, 2.4), panels=2, share=False, ratios=(1, 1.7), aspect="auto", alt=ALT)
def corner(a, b):
    a.aspect = "equal"
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.3)
    a.segment((0, 0), (0, 1), color="series1", width=2.2)
    x = (0.2, 0)
    a.segment(x, (0, 1), color="muted", width=0.8)
    a.angle(x, (0, 1), (0, 0), r=11)
    a.point(x, "x = (u, 0)", pos="below", r=1.9, size="footnotesize")
    a.point((0, 0.55), "y = (0, v)", pos="left", r=1.9, size="footnotesize")
    b.axes(0, 1, 0, 1.6, xlabel="v", ylabel="-k", xticks=[0.5, 1], yticks=[0.5, 1, 1.5], over=0.07, zero="")
    for i, u in enumerate(U):
        b.function(lambda v, u=u: k(u, v), 0, 1, n=160, color=f"series{i + 1}", width=1.3)
    b.label((0.1, k(0.1, 0.1)), "u = .1", pos="above right", size="scriptsize", color="series3", gap=3)
    b.label((0.16, k(0.2, 0.16)), "u = .2", pos="above right", size="scriptsize", color="series2", gap=3)
    b.label((0.5, k(0.4, 0.5)), "u = .4", pos="above right", size="scriptsize", color="series1", gap=3)
