"""N7, Chapter 6, fig:refl-modulus. The modulus of convexity of the plane with ||.||_p for p = 1.5, 2, 3 and 4.

The program runs alg:refl-modulus: for K unit vectors x it finds by bisection the unit vector y at the distance eps
along the sphere, and it takes the least value of 1 - ||(x + y)/2||_p. It checks the result for p = 2 against the
formula 1 - sqrt(1 - eps^2/4) of Hilbert spaces, and the values at eps = 1 that the text and the Go program give.
"""

import math

from mhb.figlib import FULL, figure

K = 720
PS = (1.5, 2, 3, 4)


def norm(p, v):
    return (abs(v[0]) ** p + abs(v[1]) ** p) ** (1 / p)


def unit(p, t):
    d = (math.cos(t), math.sin(t))
    r = norm(p, d)
    return (d[0] / r, d[1] / r)


def modulus(p, eps):
    best = 1.0
    for k in range(K):
        t = 2 * math.pi * k / K
        x = unit(p, t)
        lo, hi = 0.0, math.pi
        for _ in range(50):
            mid = (lo + hi) / 2
            y = unit(p, t + mid)
            if norm(p, (x[0] - y[0], x[1] - y[1])) < eps:
                lo = mid
            else:
                hi = mid
        y = unit(p, t + hi)
        best = min(best, 1 - norm(p, ((x[0] + y[0]) / 2, (x[1] + y[1]) / 2)))
    return best


EPS = [0.05 * i for i in range(1, 40)] + [1.98]
CURVES = {p: [(0.0, 0.0)] + [(e, modulus(p, e)) for e in EPS] + [(2.0, 1.0)] for p in PS}
for e, d in CURVES[2][1:-1]:
    assert abs(d - (1 - math.sqrt(1 - e * e / 4))) < 1e-6
AT1 = {1.5: 0.06712, 2: 0.13397, 3: 0.04354, 4: 0.01601}
for p in PS:
    assert abs(modulus(p, 1) - AT1[p]) < 2e-5

ALT = ("A graph of four increasing curves over the interval from 0 to 2, each from 0 at the left end to 1 at the "
       "right end. The curve for p = 2 is the highest. Below it come the curves for p = 1.5, then 3, then 4, "
       "which stays close to 0 up to about 1 and then rises steeply. A legend at the top left names the four "
       "line styles.")

STYLE = {1.5: ("series2", "dashed"), 2: ("series1", "solid"), 3: ("series2", "solid"), 4: ("muted", "solid")}


@figure("n7-refl-modulus", size=(4.25, 2.4), aspect="auto", alt=ALT)
def modulus_fig(c):
    c.axes(0, 2.05, 0, 1.05, xlabel=r"\varepsilon", ylabel=r"\delta", xticks=[0.5, 1, 1.5, 2],
           yticks=[0.5, 1], over=0.1)
    for p in PS:
        colour, dash = STYLE[p]
        c.path(CURVES[p], color=colour, width=0.9, dash=dash)
    for i, p in enumerate(PS):
        colour, dash = STYLE[p]
        y = 0.95 - 0.12 * i
        c.path([(0.12, y), (0.37, y)], color=colour, width=0.9, dash=dash)
        c.label((0.37, y), f"p = {p}", pos="right", size="scriptsize")
