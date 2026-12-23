"""N20, Chapter 2, fig:lipf-mcshane. The largest and the smallest extension of three data with the constant 1.

The data are f(0) = 0, f(1) = 1 and f(3) = 0. The program checks that both extensions take the data, that they have the
constant 1, and the values 3/2 at 3/2 and -1/2 at 5/2 of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DATA = [(0, 0), (1, 1), (3, 0)]


def hi(x):
    return min(y + abs(x - a) for a, y in DATA)


def lo(x):
    return max(y - abs(x - a) for a, y in DATA)


for a, y in DATA:
    assert math.isclose(hi(a), y, abs_tol=1e-12) and math.isclose(lo(a), y, abs_tol=1e-12)
assert math.isclose(hi(1.5), 1.5) and math.isclose(lo(2.5), -0.5)
assert math.isclose(hi(2), 1) and math.isclose(lo(2), 0, abs_tol=1e-12)
xs = np.linspace(-0.8, 3.8, 1841)
for h in (hi, lo):
    vals = np.array([h(x) for x in xs])
    assert np.all(np.abs(np.diff(vals)) <= (xs[1] - xs[0]) * (1 + 1e-9))
KNOTS = [-0.8, 0, 1, 1.5, 2.5, 3, 3.8]
for a, b in zip(KNOTS, KNOTS[1:]):
    for h in (hi, lo):
        assert math.isclose(h((a + b) / 2), (h(a) + h(b)) / 2, abs_tol=1e-12)
UP = [(x, hi(x)) for x in KNOTS]
DOWN = [(x, lo(x)) for x in KNOTS]
ALT = ("Three dots at (0, 0), (1, 1) and (3, 0). Two broken lines with slopes 1 and minus 1 go through all three dots. Between "
       "0 and 1 they are one line. Between 1 and 3 they enclose a shaded parallelogram, and outside the dots a shaded wedge on "
       "each side.")


@figure("n20-lipf-mcshane", size=(FULL * 0.8, 2.2), alt=ALT)
def draw(c):
    c.region(UP + DOWN[::-1], color="accent", k=0.82)
    c.axes(-0.8, 3.8, -0.8, 1.6, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1], zero="", over=0.15,
           xticklabels=["1", "2", ""])
    c.path(UP, color="accent", width=1.4)
    c.path(DOWN, color="ink", width=1.0)
    c.points(DATA, r=2.4)
    c.label((3, 0), "3", pos="below", size="footnotesize", gap=5)
    c.label((1.5, 1.5), "F^+", pos="above right", color="accent", gap=2)
    c.label((2.5, -0.5), "F^-", pos="below", gap=3)
