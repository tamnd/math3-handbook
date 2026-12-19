"""N5, Chapter 3, fig:cint-homotopy.

A straight homotopy H(s, t) = (1 - t) gamma_0(s) + t gamma_1(s) in C minus 0, from gamma_0(s) =
(1 + 0.4 cos 6 pi s) e^{2 pi i s} to gamma_1 = C(0, 0.6). The curves for t = 0.25, 0.5 and 0.75 lie between them,
and the thin segments are the paths t -> H(s, t) for 12 values of s. All the curves stay at a distance at least 0.6
from 0.

The method: the program evaluates H on a grid of 400 by 101 points and checks that |H| >= 0.6 everywhere, with
equality reached.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def g0(s):
    return (1 + 0.4 * math.cos(6 * math.pi * s)) * cmath.exp(2j * math.pi * s)


def g1(s):
    return 0.6 * cmath.exp(2j * math.pi * s)


def H(s, t):
    return (1 - t) * g0(s) + t * g1(s)


MIN = min(abs(H(k / 400, j / 100)) for k in range(400) for j in range(101))
assert MIN >= 0.6 - 1e-12 and abs(MIN - 0.6) < 1e-9
ALT = ("A closed curve with three rounded lobes around the origin, reaching out to radius 1.4 and in to radius 0.6, "
       "and a circle of radius 0.6 inside it. Three intermediate curves, with smaller and smaller lobes, lie between "
       "the two. Twelve thin segments run from points of the outer curve straight to the matching points of the "
       "circle. The origin is marked and no curve passes through it.")


def pts(f):
    return [(f(k / 400).real, f(k / 400).imag) for k in range(401)]


@figure("n5-cint-homotopy", size=(FULL * 0.62, 2.4), aspect="equal", alt=ALT)
def homotopy(c):
    for k in range(12):
        s = k / 12
        c.segment((g0(s).real, g0(s).imag), (g1(s).real, g1(s).imag), color="muted", width=0.4)
    for t in (0.25, 0.5, 0.75):
        c.curve(pts(lambda s: H(s, t)), color="muted", width=0.8)
    c.curve(pts(g0), color="accent")
    c.curve(pts(g1), color="ink", width=1.2)
    c.point((0, 0), "0", pos="below")
    c.label((1.4, 0), r"\gamma_0", pos="right")
    c.label((0.6 * math.cos(2.4), 0.6 * math.sin(2.4)), r"\gamma_1", pos="below right", size="footnotesize")
