"""N24, Chapter 6, fig:plem-principal. The gap in the curve for a principal value.

The curve is y = 0.35 x^2 + 0.12 x^3 near t = 0. The gap is the part in the circle with the radius 0.62 around t. The
program finds both ends of the gap by bisection and checks their distance from t.
"""

import math

from mhb.figlib import FULL, figure

E = 0.62


def g(x):
    return 0.35 * x * x + 0.12 * x ** 3


def end(sign):
    lo, hi = 0.0, E
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.hypot(mid, g(sign * mid)) < E else (lo, mid)
    return sign * lo


A, B = end(-1), end(1)
assert abs(math.hypot(A, g(A)) - E) < 1e-9 and abs(math.hypot(B, g(B)) - E) < 1e-9

ALT = ("A piece of a curve that runs from left to right through a point t. A circle around t cuts out a gap. The curve is "
       "drawn thick outside the circle and dashed inside it. Two radii of the same length epsilon lead from t to the ends of "
       "the gap.")


@figure("n24-plem-principal", size=(FULL * 0.72, 2.1), alt=ALT)
def principal(c):
    c.view(-1.75, 1.75, -0.75, 1.35)
    c.circle((0, 0), E, color="muted", width=0.6)
    for a, b in ((-1.7, A), (B, 1.45)):
        c.curve([(a + (b - a) * i / 60, g(a + (b - a) * i / 60)) for i in range(61)], color="series1", width=1.6)
    c.curve([(A + (B - A) * i / 60, g(A + (B - A) * i / 60)) for i in range(61)], color="series1", width=0.7, dash="dashed")
    c.arrow((1.15, g(1.15)), (1.19, g(1.19)), color="series1", width=1.6)
    for x in (A, B):
        c.segment((0, 0), (x, g(x)), color="ink", width=0.6)
        c.point((x, g(x)), color="series1", r=1.9)
    c.point((0, 0), color="ink", r=1.9)
    c.label((0, 0), "t", pos="below", gap=5)
    c.label((A / 2, g(A) / 2), r"\varepsilon", pos="above", size="footnotesize", gap=4)
    c.label((B / 2, g(B) / 2), r"\varepsilon", pos="above", size="footnotesize", gap=4)
    c.label((-1.45, g(-1.45)), r"\Gamma", pos="above", gap=6)
