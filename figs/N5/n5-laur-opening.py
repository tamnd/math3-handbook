"""N5, Chapter 5, fig:laur-opening.

The rings where f(z) = 1/(z(z - 1)) is a Laurent series. (a) About 0: the punctured disc 0 < |z| < 1 and the outside
|z| > 1, split by the unit circle through the pole 1. (b) About 1: the punctured disc 0 < |z - 1| < 1.

The method: the program checks the three series of the chapter against f at sample points of each ring.
"""

import cmath
import math

from mhb.figlib import WIDE, figure


def f(z):
    return 1 / (z * (z - 1))


def inner(z):
    return -1 / z - sum(z ** n for n in range(400))


def outer(z):
    return sum(z ** -n for n in range(2, 400))


def near(z):
    u = z - 1
    return 1 / u - sum((-u) ** n for n in range(400))


for k in range(12):
    e = cmath.exp(2j * math.pi * (k + 0.3) / 12)
    assert abs(inner(0.5 * e) - f(0.5 * e)) < 1e-9
    assert abs(outer(2.0 * e) - f(2.0 * e)) < 1e-9
    assert abs(near(1 + 0.5 * e) - f(1 + 0.5 * e)) < 1e-9
ALT = ("Two panels. On the left, the unit circle about 0: the inside is shaded in one colour and a band outside it "
       "in another, with hollow points at 0 and 1. On the right, the unit circle about 1 with its inside shaded, "
       "and hollow points at 0 and 1.")


def ring(c, r1, r2, m=160):
    o = [(c + r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    i = [(c + r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return o + i


def disc(c, r, m=160):
    return [(c + r * math.cos(2 * math.pi * k / m), r * math.sin(2 * math.pi * k / m)) for k in range(m)]


@figure("n5-laur-opening", size=(WIDE, 2.0), panels=2, share=False, aspect="equal", alt=ALT)
def opening(a, b):
    a.view(-1.75, 1.75, -1.65, 1.65)
    a.region(disc(0, 1), color="series1", k=0.8)
    a.region(ring(0, 1, 1.6), color="series2", k=0.8)
    a.circle((0, 0), 1, color="ink", width=0.8)
    a.point((0, 0), label="0", pos="below left", hollow=True)
    a.point((1, 0), label="1", pos="below right", hollow=True)
    a.label((-0.35, 0.45), "0 < |z| < 1", size="scriptsize")
    a.label((0, 1.3), "|z| > 1", size="scriptsize")
    a.caption = "About $0$"
    b.view(-0.75, 2.75, -1.65, 1.65)
    b.region(disc(1, 1), color="series3", k=0.8)
    b.circle((1, 0), 1, color="ink", width=0.8)
    b.point((0, 0), label="0", pos="left", hollow=True)
    b.point((1, 0), label="1", pos="below right", hollow=True)
    b.label((1, 0.5), "0 < |z - 1| < 1", size="scriptsize")
    b.caption = "About $1$"
