"""N5, Chapter 12, fig:gz-natural-boundary.

The modulus of f(z) = sum z^{2^n} along three radii r w, 0 <= r < 1, that end at the roots of unity w = 1, w = i and
w = e^{i pi/4}, drawn against x = log10(1/(1 - r)), so that x = 6 is r = 1 - 10^{-6}. On each radius the modulus grows
without bound, about like log2(1/(1 - r)); at r = 1 - 10^{-6} it is 19.60 for w = 1 and
log2(10^6) = 19.93.

The method: the program sums the series until the terms are below 10^{-17}, and checks the value quoted, that the
three moduli increase along the grid for x >= 1, and that each is within 4 of log2(1/(1 - r)) at x = 6.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    s, n = 0j, 0
    while True:
        t = z ** (2 ** n)
        if abs(t) < 1e-17:
            return s
        s += t
        n += 1


WS = [1, 1j, cmath.exp(1j * math.pi / 4)]
XS = [k * 0.05 for k in range(121)]
CURVES = [[(x, abs(f((1 - 10 ** (-x)) * w))) for x in XS] for w in WS]
assert abs(CURVES[0][-1][1] - 19.60) < 0.005
for cur in CURVES:
    ys = [y for x, y in cur if x >= 1]
    assert all(b > a for a, b in zip(ys, ys[1:]))
    assert abs(cur[-1][1] - math.log2(1e6)) < 4

ALT = ("Three increasing curves over the interval from 0 to 6, for the radii to 1, to i and to the eighth root of "
       "unity e^{i pi/4}. All three rise along lines of about the same slope, and the curve for 1 reaches about 19.6.")


@figure("n5-gz-natural-boundary", size=(FULL * 0.62, 1.6), aspect="auto", alt=ALT)
def natural(c):
    c.axes(0, 6, 0, 20, xlabel=r"\log_{10}\frac{1}{1-r}", ylabel=r"|f(rw)|", xticks=[1, 2, 3, 4, 5, 6],
           yticks=[5, 10, 15, 20])
    for cur, col, dash in zip(CURVES, ("accent", "ink", "muted"), ("solid", "dashed", "solid")):
        c.curve(cur, color=col, dash=dash)
    c.label(CURVES[0][-1], "w = 1", pos="above left", size="footnotesize")
    c.label(CURVES[1][-1], "w = i", pos="right", size="footnotesize")
    c.label(CURVES[2][-1], r"w = e^{i\pi/4}", pos="below right", size="footnotesize")
