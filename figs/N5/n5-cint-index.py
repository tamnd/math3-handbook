"""N5, Chapter 3, fig:cint-index.

The curve gamma(t) = e^{2it} + 0.8 e^{it}, 0 <= t <= 2 pi, which turns twice around 0. Its complement has three
components: the inner loop, where the index is 2; the region between the loops, where it is 1; and the unbounded
component, where it is 0.

The method: the program computes the index at sample points of the three components by the sum of the turning
angles of a polygon with 4000 corners, and checks 2 at 0 and -0.5, 1 at 1.2 and 0.5i, and 0 at 3.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 4000
G = [cmath.exp(2j * 2 * math.pi * k / N) + 0.8 * cmath.exp(2j * math.pi * k / N) for k in range(N)]


def index(a):
    return sum(cmath.phase((G[(k + 1) % N] - a) / (G[k] - a)) for k in range(N)) / (2 * math.pi)


for a, want in ((0, 2), (-0.5, 2), (-0.35, 2), (1.2, 1), (0.5j, 1), (0.75 + 0.75j, 1), (3, 0), (1.6 + 1.25j, 0)):
    assert abs(index(a) - want) < 1e-9
# The double point: Im gamma(t) = sin t (2 cos t + 0.8) = 0 at cos t = -0.4, where gamma(t) = -1.
T1 = math.acos(-0.4)
assert abs(cmath.exp(2j * T1) + 0.8 * cmath.exp(1j * T1) + 1) < 1e-12
ALT = ("A closed curve shaped like a limacon: a large outer loop that reaches 1.8 on the right, and a smaller inner "
       "loop around the origin that reaches 0.2 on the right and meets the outer loop at a double point at -1. "
       "The inner loop is shaded dark and marked 2, the region between the loops is shaded light and marked 1, and "
       "the outside is marked 0.")


def tg(t):
    z = cmath.exp(2j * t) + 0.8 * cmath.exp(1j * t)
    return (z.real, z.imag)


@figure("n5-cint-index", size=(FULL * 0.6, 2.2), aspect="equal", alt=ALT)
def index_fig(c):
    m = 600
    outer = [tg(-T1 + (2 * T1) * k / m) for k in range(m + 1)]
    inner = [tg(T1 + (2 * math.pi - 2 * T1) * k / m) for k in range(m + 1)]
    c.region(outer, color="accent", k=0.85)
    c.region(inner, color="accent", k=0.6)
    full = [tg(2 * math.pi * k / 800) for k in range(801)]
    c.curve(full)
    for t in (0.3, math.pi):
        p, q = tg(t), tg(t + 0.12)
        c.arrow(p, q, color="accent")
    c.point((0, 0))
    c.label((-0.35, 0), "2", pos="center")
    c.label((0.75, 0.75), "1", pos="center")
    c.label((1.6, 1.25), "0", pos="center")
    c.label((0, 0), "0", pos="below", size="footnotesize")
