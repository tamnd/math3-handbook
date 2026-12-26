"""P7, Chapter 4, fig:umpt-bioequivalence. The power of the best test of |theta| >= 0.2 with the size 0.05 for the mean of
n = 100, 200 and 400 values from N(theta, 1). The program finds the cuts and checks the powers at 0.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

D = 0.2


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def power(n, c, t):
    r = math.sqrt(n)
    return cdf(r * (c - t)) - cdf(r * (-c - t))


def cut(n):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if power(n, c, D) < 0.05 else (lo, c)
    return lo


CUT = {n: cut(n) for n in (100, 200, 400)}
assert abs(CUT[100] - 0.0425) < 5e-5
for n, top in ((100, 0.329), (200, 0.764), (400, 0.981)):
    assert abs(power(n, CUT[n], 0) - top) < 5e-4 and abs(power(n, CUT[n], -D) - 0.05) < 1e-9
    assert all(power(n, CUT[n], t) < 0.05 for t in (0.21, 0.3, -0.21, -0.3))

ALT = ("Three bell curves with the top at 0: 0.33 for n = 100, 0.76 for n = 200 and 0.98 for n = 400. All pass through the "
       "height 0.05 at -0.2 and 0.2, the ends of a tinted strip.")
DASH = {100: ("ink", "dotted"), 200: ("ink", "dashed"), 400: ("accent", "solid")}


@figure("p7-umpt-bioequivalence", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def bioequivalence(c):
    c.region([(-D, 0), (D, 0), (D, 1.05), (-D, 1.05)])
    c.axes(-0.4, 0.4, 0, 1.05, xlabel="\\theta", ylabel="", xticks=[-0.2, 0.2], yticks=[0.25, 0.5], over=0.03)
    for n, (col, dash) in DASH.items():
        c.curve([(float(t), power(n, CUT[n], float(t))) for t in np.linspace(-0.4, 0.4, 161)], color=col, dash=dash)
    for s in (-D, D):
        c.point((s, 0.05))
    c.label((0.085, 0.8), "n = 400", pos="right", color="accent", size="footnotesize")
    c.label((0.096, 0.46), "n = 200", pos="left", size="footnotesize")
    c.label((0, 0.12), "n = 100", pos="right", size="footnotesize")
