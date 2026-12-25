"""A7, Chapter 12, fig:flt-dimension. The dimension formula 2 = 1 + 1 for the family xy = t at the origin.

The program computes the three dimensions from point counts over finite fields: a set with about q^d points over F_q
has dimension d. The plane has q^2 points, the t-line q, and the fibre xy = 0 has 2q - 1.
"""

from math import log

import numpy as np

from mhb.figlib import WIDE, figure


def dimension(count):
    """The exponent d in count(q) ~ c q^d, from two primes."""
    p, q = 101, 211
    return round(log(count(q) / count(p)) / log(q / p))


def fibre(q):
    n = sum(1 for x in range(q) for y in range(q) if x * y % q == 0)
    assert n == 2 * q - 1
    return n


TOTAL, BASE, FIBRE = dimension(lambda q: q * q), dimension(lambda q: q), dimension(fibre)
assert (TOTAL, BASE, FIBRE) == (2, 1, 1) and TOTAL == BASE + FIBRE

ALT = ("On the left a square, the total space of dimension 2, with the two axes drawn thick, thin hyperbolas in all four "
       "quadrants and a dot at the origin. An arrow leads to the right to a horizontal line, the t-line of dimension 1, with a dot "
       "at t = 0. The labels give the dimension 2 under the square, the dimension 1 of the fibre xy = 0 beside it, and the "
       "dimension 1 under the t-line.")

R = 1.3
X0, X1 = 3.6, 6.4


@figure("a7-flt-dimension", size=(WIDE * 0.8, 2.6), alt=ALT)
def dimension_formula(c):
    c.region([(-R, -R), (R, -R), (R, R), (-R, R)], color="accent", k=0.88, edge="muted", width=0.5)
    for t0 in (0.25, 0.8):
        xs = np.exp(np.linspace(np.log(t0 / R), np.log(R), 41))
        assert np.allclose(xs * (t0 / xs), t0)
        for sx, sy in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
            c.path([(sx * x, sy * t0 / x) for x in xs], color="muted", width=0.5)
    c.segment((-R, 0), (R, 0), color="accent", width=2.0)
    c.segment((0, -R), (0, R), color="accent", width=2.0)
    c.point((0, 0), color="ink", r=2.4)
    c.label((R, 0), "xy = 0", pos="right", size="footnotesize", color="accent")
    c.arrow((R + 1.0, 0.0), (X0 - 0.3, 0.0), color="ink", width=0.8)
    c.label(((R + 1.0 + X0 - 0.3) / 2, 0.0), "t = xy", pos="above", size="footnotesize")
    c.segment((X0, 0), (X1, 0), color="ink", width=1.0)
    c.point(((X0 + X1) / 2, 0), color="accent", r=2.4)
    c.label(((X0 + X1) / 2, 0), "t = 0", pos="above", size="footnotesize", color="accent")
    c.label((0, -R - 0.1), rf"\dim B = {TOTAL}", pos="below", size="footnotesize")
    c.label(((X0 + X1) / 2, -0.15), rf"\dim A = {BASE}", pos="below", size="footnotesize")
    c.label((R, -0.35), rf"\dim B/\mathfrak{{m}}B = {FIBRE}", pos="right", size="footnotesize", color="accent")
