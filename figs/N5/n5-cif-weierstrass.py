"""N5, Chapter 4, fig:cif-weierstrass.

The partial sums s_n(z) = 1 + z + ... + z^{n-1} of the geometric series converge to 1/(1 - z) on the unit disc,
locally uniformly but not uniformly. On the real segment [0, 1) the error is x^n/(1 - x). On the closed disc of
radius 0.8 the largest error is 0.8^n/0.2, which tends to 0; on the whole disc the error is unbounded for each n. The
figure shows the error for n = 4, 8 and 16, and shades the part [0, 0.8].

The method: the program checks the largest error on [0, 0.8] for each n against 0.8^n/0.2.
"""

from mhb.figlib import FULL, figure

NS = (4, 8, 16)
XS = [k / 400 for k in range(390)]


def err(n, x):
    return x ** n / (1 - x)


for n in NS:
    assert abs(max(err(n, x) for x in XS if x <= 0.8) - 0.8 ** n / 0.2) < 1e-12
assert err(16, 0.8) < 0.15
ALT = ("A graph over the interval from 0 to 1. A light band covers the part from 0 to 0.8. Three curves start at 0 and "
       "rise towards infinity near 1; the curve for n = 4 rises first and the curve for n = 16 stays near 0 over the "
       "whole band.")


@figure("n5-cif-weierstrass", size=(FULL * 0.62, 2.2), aspect="auto", alt=ALT)
def weierstrass(c):
    c.view(-0.08, 1.12, -0.25, 3.3)
    c.region([(0, 0), (0.8, 0), (0.8, 3), (0, 3)], color="muted")
    c.axes(0, 1.0, 0, 3.0, xlabel="x", ylabel="", xticks=[0.8, 1], yticks=[1, 2, 3], over=0.06)
    c.segment((1, 0), (1, 3), color="muted", width=0.4, dash="dashed")
    for k, n in enumerate(NS):
        pts = [(x, err(n, x)) for x in XS if err(n, x) <= 3]
        c.curve(pts, color=f"series{k + 1}", width=1.0)
        c.label((0.08, 2.6 - 0.35 * k), f"n = {n}", pos="right", size="scriptsize", color=f"series{k + 1}")
