"""N6, Chapter 10, fig:ldiff-maximal. The maximal function of a Gaussian.

f(x) = exp(-x^2), with the primitive sqrt(pi)/2 erf(x), so each average over (x - r, x + r) is exact. Mf(x) is the
largest of these averages over the radii r = 0.0025, 0.005, ..., 15. The dashed curve is sqrt(pi)/(2|x|), the whole
mass sqrt(pi) divided by 2|x|. A ball of radius |x| about x holds only half the mass. The best balls reach past 0, hold
almost all of it, and are a little longer than 2|x|, so Mf stays below the dashed curve.

The program checks Mf(0) = 1, Mf >= f, Mf(6) = 0.118 to three places, and Mf(x) < sqrt(pi)/(2|x|) for |x| >= 2.
"""

import math

from mhb.figlib import FULL, figure

SQ = math.sqrt(math.pi)


def f(x):
    return math.exp(-x * x)


def F(x):
    return SQ / 2 * math.erf(x)


RADII = [0.0025 * k for k in range(1, 6001)]


def M(x):
    return max((F(x + r) - F(x - r)) / (2 * r) for r in RADII)


def tail(x):
    return SQ / (2 * abs(x))


assert abs(M(0) - 1) < 1e-5
assert all(M(x) >= f(x) - 1e-5 for x in [0.25 * k for k in range(-24, 25)])
assert round(M(6), 3) == 0.118, M(6)
assert all(M(x) < tail(x) for x in (2, 3, 4, 5, 6))

ALT = ("The bell curve exp(-x^2) on [-6, 6] and its maximal function, which equals 1 at 0, lies above the bell curve "
       "and falls slowly on both sides. Dashed curves sqrt(pi)/(2|x|) lie a little above the maximal function far "
       "from 0.")


@figure("n6-ldiff-maximal", size=(FULL, 1.8), aspect="auto", alt=ALT)
def maximal(c):
    c.axes(-6.2, 6.2, 0, 1.15, xlabel="x", ylabel="", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[0.5, 1],
           origin=(-6.2, 0), zero="", over=0.25)
    c.function(tail, -6.2, -0.8, n=200, color="muted", width=0.7, dash="dashed")
    c.function(tail, 0.8, 6.2, n=200, color="muted", width=0.7, dash="dashed")
    c.function(f, -6.2, 6.2, n=300, color="ink", width=1.0)
    c.function(M, -6.2, 6.2, n=250, color="accent", width=1.1)
