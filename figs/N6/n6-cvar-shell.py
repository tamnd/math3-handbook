"""N6, Chapter 11, fig:cvar-shell. The density of the radius |X| of a standard Gaussian vector X in R^n.

X has the density (2 pi)^(-n/2) exp(-|x|^2 / 2) on R^n. By the radial formula, |X| has the density
q_n(r) = r^(n-1) exp(-r^2 / 2) / (2^(n/2 - 1) Gamma(n/2)) on (0, infinity). The curves are drawn for n = 2, 10, 50
and 100 on [0, 14]. Each q_n is largest at sqrt(n - 1), with a height near 0.57 for large n, and the mass sits near
sqrt(n): the part in |r - sqrt(n)| < 1 is about 0.84, and the part in |r - sqrt(n)| < 2 is more than 0.995.

The program checks the total mass 1, the second moment n, the places and heights of the maxima, and these parts.
"""

import math

from mhb.figlib import FULL, figure

NS = (2, 10, 50, 100)


def q(n, r):
    if r <= 0:
        return 0.0
    return math.exp((n - 1) * math.log(r) - r * r / 2 - (n / 2 - 1) * math.log(2) - math.lgamma(n / 2))


def integral(g, a, b, k=4000):
    """Simpson's rule with k (even) steps."""
    h = (b - a) / k
    return h / 3 * sum((1 if i in (0, k) else 4 if i % 2 else 2) * g(a + i * h) for i in range(k + 1))


for n in NS:
    s = math.sqrt(n)
    assert abs(integral(lambda r: q(n, r), 0, 30) - 1) < 1e-6
    assert abs(integral(lambda r: r * r * q(n, r), 0, 30) - n) < 1e-4
    top = math.sqrt(n - 1)
    assert q(n, top) > max(q(n, top - 0.01), q(n, top + 0.01))
    assert 0.56 < q(n, top) < 0.61
    assert abs(integral(lambda r: q(n, r), s - 1, s + 1) - 0.84) < 0.025
    assert integral(lambda r: q(n, r), max(s - 2, 0), s + 2) > 0.995
    assert q(n, 14) < 0.001
assert abs(q(2, 1) - 0.6065) < 1e-4 and abs(q(100, math.sqrt(99)) - 0.5647) < 1e-4

# Each label sits above the peak of its curve, and the other curves are low there.
LAB = {n: (math.sqrt(n - 1), q(n, math.sqrt(n - 1)) + 0.03) for n in NS}
for n in NS:
    x, _ = LAB[n]
    assert all(q(m, x) < 0.1 for m in NS if m != n)

ALT = ("A graph against the radius r from 0 to 14 with four bell-shaped curves, the densities of the length of a "
       "standard Gaussian vector in dimension 2, 10, 50 and 100. Their peaks have about the same height, near 0.57, "
       "and sit at r = 1, 3, 7 and 9.95. The curves for larger n are further right and do not get wider.")


@figure("n6-cvar-shell", size=(FULL, 1.9), aspect="auto", alt=ALT)
def shell(c):
    c.axes(0, 14, 0, 0.72, xlabel="r", ylabel="q_n(r)", xticks=[1, 3, 5, 7, 10], yticks=[0.25, 0.5], over=0.04)
    for n, col in zip(NS, ("series1", "series2", "series3", "series4")):
        c.function(lambda r, n=n: q(n, r), 0, 14, n=400, color=col, width=1.0)
        c.label(LAB[n], "n = " + str(n), pos="above", color=col)
