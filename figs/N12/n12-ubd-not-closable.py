"""N12, Chapter 1, fig:ubd-not-closable. The operator A f = f(0) h on C_c(R) is not closable.

Left: the tents f_n(x) = max(0, 1 - n |x|) for n = 1, 2, 4, 8. Right: the graph of A on the line spanned by f_n, in
the plane with the coordinates ||f||_2 and the multiple of h in A f. Since A f_n = h and ||f_n||_2 = sqrt(2/(3n)),
this is the line through 0 with slope sqrt(3n/2), and the point (f_n, h) sits at (sqrt(2/(3n)), 1). The program
checks ||f_n||_2^2 = 2/(3n) by Simpson's rule and that the points tend to (0, 1).
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 2, 4, 8)


def tent(n, x):
    return max(0.0, 1 - n * abs(x))


def simpson(f, a, b, m):
    h = (b - a) / m
    return (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, m))) * h / 3


for n in NS:   # the integrand is a polynomial on [-1/n, 0] and on [0, 1/n]
    sq = 2 * simpson(lambda x: tent(n, x) ** 2, 0, 1 / n, 200)
    assert abs(sq - 2 / (3 * n)) < 1e-12
NORM = {n: math.sqrt(2 / (3 * n)) for n in NS}
assert abs(NORM[1] - 0.8165) < 1e-4 and NORM[8] < 0.29
assert all(abs(1 / NORM[n] - math.sqrt(1.5 * n)) < 1e-12 for n in NS)

ALT = ("Two panels. Left: four tents of height 1 at x = 0, with half-widths 1, 1/2, 1/4 and 1/8, labeled n = 1, 2, "
       "4, 8. Right: the horizontal axis labeled ||f||_2, and the vertical axis, without a label, for the multiple "
       "of h. Four lines through the origin with slopes sqrt(3n/2); on each a dot at height 1, at the distances "
       "0.82, 0.58, 0.41 and 0.29 from the vertical axis. A hollow dot at (0, 1) marks the limit (0, h), which lies "
       "on none of the lines.")


@figure("n12-ubd-not-closable", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def not_closable(left, right):
    left.axes(-1.2, 1.2, 0, 1.15, xlabel="x", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=(), over=0.1,
              origin=(0, 0))
    right.axes(0, 1.0, 0, 1.6, xlabel=r"\lVert f \rVert_2", ylabel="", xticks=[0.5, 1], yticks=(), over=0.08)
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        left.path([(-1.2, 0), (-1 / n, 0), (0, 1), (1 / n, 0), (1.2, 0)], color=col, width=0.9)
        s = 1 / NORM[n]
        x1 = min(1.0, 1.6 / s)
        right.segment((0, 0), (x1, s * x1), color=col, width=0.9)
        right.point((NORM[n], 1), color=col, r=1.4)
    for i, n in enumerate(NS):   # a column of labels in the free corner above the tent n = 1
        left.label((0.62, 1.0 - 0.15 * i), f"n = {n}", pos="right", size="scriptsize", color=f"series{i + 1}", gap=0)
    right.label((NORM[1], 1), "n = 1", pos="below right", size="scriptsize", color="series1", gap=3)
    right.label((1.5 * NORM[8], 1.5), "n = 8", pos="left", size="scriptsize", color="series4", gap=3)
    right.point((0, 1), color="ink", hollow=True, r=1.6)
    right.label((0, 1), r"(0, h)", pos="left", size="scriptsize", gap=4)
