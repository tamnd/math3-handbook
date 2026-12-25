"""N9, Chapter 7, fig:psv-laplace-series. Partial sums of the Laplace series for the data 1 above and 0 below.

The sum is 1/2 + sum over odd l of a_l r^l P_l(cos phi). The coefficients come from the exact integrals of the Legendre
polynomials on [0, 1]. The program asserts 3/4, -7/16, 11/32 and -75/256 and the values on the axis at r = 1/2.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

TOP = 15


def legendre(top):
    """The coefficient lists of P_0, ..., P_top, lowest power first, as fractions."""
    p = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for l in range(1, top):
        q = [Fraction(0)] + [Fraction(2 * l + 1, l + 1) * c for c in p[l]]
        for i, c in enumerate(p[l - 1]):
            q[i] -= Fraction(l, l + 1) * c
        p.append(q)
    return p


P = legendre(41)
A = [Fraction(2 * l + 1, 2) * sum(c / (i + 1) for i, c in enumerate(P[l])) for l in range(42)]
assert A[0] == Fraction(1, 2) and all(A[l] == 0 for l in range(2, 42, 2))
assert [A[l] for l in (1, 3, 5, 7)] == [Fraction(3, 4), Fraction(-7, 16), Fraction(11, 32), Fraction(-75, 256)]


def values(top, x):
    p = [1.0, x]
    for l in range(1, top):
        p.append(((2 * l + 1) * x * p[l] - l * p[l - 1]) / (l + 1))
    return p


def partial(top, r, x):
    return sum(float(a) * r ** l * p for l, (a, p) in enumerate(zip(A, values(max(top, 1), x))) if l <= top)


assert [f"{partial(l, 0.5, 1.0):.4f}" for l in (0, 1, 3, 5, 7)] == ["0.5000", "0.8750", "0.8203", "0.8311", "0.8288"]
assert abs(partial(41, 0.5, 1.0) - 0.8291796) < 1e-6

ALT = ("Two panels with the angle from 0 to pi. (a) The data are 1 up to pi/2 and 0 after it. The sum of degree 1 is "
       "a smooth falling curve, that of degree 3 is steeper with one wave on each side, and that of degree 15 goes "
       "in small waves around the data. (b) At r = 1/2 all three curves fall smoothly, the first from about 0.88 to "
       "about 0.12 and the others from about 0.83 to about 0.17, and the last two almost lie on each other.")

SUMS = ((1, "series1", "dotted"), (3, "series2", "dashed"), (15, "series3", "solid"))


@figure("n9-psv-laplace-series", size=(FULL * 0.9, 1.95), panels=2, share=True, aspect="auto", alt=ALT)
def draw(a, b):
    half = math.pi / 2
    for c, r in ((a, 1.0), (b, 0.5)):
        c.axes(0, math.pi, -0.15, 1.2, xlabel="", ylabel="", xticks=[half, math.pi],
               xticklabels=[r"\frac{\pi}{2}", r"\pi"], yticks=[0.5, 1], over=0.12)
        c.label((math.pi + 0.12, 0), r"\varphi", pos="right", gap=2)
        if r == 1.0:
            c.segment((0, 1), (half, 1), color="ink", width=0.6)
            c.segment((half, 0), (math.pi, 0), color="ink", width=0.6)
            c.helper((half, 0), (half, 1))
        for top, col, dash in SUMS:
            c.function(lambda t, top=top, r=r: partial(top, r, math.cos(t)), 0, math.pi, n=240, color=col, dash=dash,
                       width=1.1)
    a.label((0.3, 1.33), "1", pos="center", size="scriptsize", color="series1")
    a.label((0.98, 1.24), "3", pos="center", size="scriptsize", color="series2")
    a.label((1.35, 1.2), "15", pos="center", size="scriptsize", color="series3")
    b.label((0.25, 0.97), "1", pos="center", size="scriptsize", color="series1")
    b.label((0.45, 0.68), "3, 15", pos="center", size="scriptsize", color="series3")
