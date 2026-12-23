"""N16, Chapter 7, fig:kpm-kronecker. The skew product F(x, y) = (x + a, y + x) with a = sqrt 2 - 1.

Left: a vertical strip with a box in it, and two images, over the circle of the x. Right: the correlations of
e^(2 pi i x), which are cos(2 pi n a) in the real part, and of e^(2 pi i y), which are 0 for n >= 1. The program
asserts both lists by sums over a grid of the torus, and that the images do not wrap around the square.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

A = math.sqrt(2) - 1
X0, X1, Y0, Y1 = 0.02, 0.14, 0.08, 0.28


def f(p):
    return p[0] + A, p[1] + p[0]


BOX = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
ONE = [f(p) for p in BOX]
TWO = [f(p) for p in ONE]
assert all(0 < x < 1 and 0 < y < 1 for x, y in BOX + ONE + TWO)

N, M = 20, 64
BASE = [cmath.exp(2j * math.pi * n * A) for n in range(N + 1)]
for n in range(N + 1):
    # F^n(x, y) = (x + n a, y + n x + n (n - 1) a / 2)
    s = sum(cmath.exp(2j * math.pi * (n * i / M + n * (n - 1) * A / 2)) for i in range(M)) / M
    assert abs(abs(s) - (1 if n == 0 else 0)) < 1e-12

ALT = ("Left, a unit square with three vertical strips; each has a small box, and the box leans more from strip to "
       "strip. Under the square a line shows the three intervals of x and arrows from each to the next. Right, points "
       "over n from 0 to 20: one kind moves between -1 and 1, the other is 1 at n = 0 and 0 after that.")


@figure("n16-kpm-kronecker", size=(FULL * 0.95, 2.5), panels=2, share=False, aspect="auto", ratios=(1.0, 1.35), alt=ALT)
def kronecker(left, right):
    for i, q in enumerate((BOX, ONE, TWO)):
        a, b = X0 + i * A, X1 + i * A
        left.polygon([(a, 0), (b, 0), (b, 1), (a, 1)], fill=tint("accent", 0.88), color=None)
        left.polygon(q, fill=tint("accent", 0.45), color="accent", width=0.6)
        left.segment((a, -0.2), (b, -0.2), color="accent", width=2.4)
        if i < 2:
            left.arrow((b + 0.02, -0.2), (a + A - 0.02, -0.2), color="ink", width=0.7)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.7)
    left.segment((0, -0.24), (0, -0.16), color="ink", width=0.7)
    left.segment((1, -0.24), (1, -0.16), color="ink", width=0.7)
    left.label((0, 0.5), "y", pos="left", size="footnotesize")
    left.label((1, -0.2), "x", pos="right", size="footnotesize", gap=4)
    right.axes(0, 21, -1.15, 1.2, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], xticklabels=["5", "10", "15", "20"],
               yticks=[-1, 0, 1], yticklabels=["-1", "0", "1"], origin=(0, -1.15), zero="", over=0.0)
    right.segment((0, 0), (20.5, 0), color="muted", width=0.4)
    run = [(n, BASE[n].real) for n in range(N + 1)]
    right.polyline(run, color="accent", width=0.5)
    for p in run:
        right.point(p, color="accent", r=1.7)
    for n in range(1, N + 1):
        right.point((n, 0), color="ink", r=1.5)
    right.label((5, BASE[5].real), r"e^{2\pi i x}", pos="above", size="footnotesize", gap=4)
    right.label((14.5, -0.04), r"e^{2\pi i y}", pos="below", size="footnotesize", gap=4)
