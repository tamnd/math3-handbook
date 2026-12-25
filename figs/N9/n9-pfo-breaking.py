"""N9, Chapter 2, fig:pfo-breaking. The characteristics of u_t + u u_x = 0 with g(x) = 1/(1 + x^2).

The lines are x = xi + t g(xi). Neighboring lines cross where 1 + t g'(xi) = 0, on the curve t = (1 + xi^2)^2/(2 xi),
x = xi + (1 + xi^2)/(2 xi) with xi > 0. The program asserts that the first crossing is at T = 8/(3 sqrt 3) = 1.5396 at
x = sqrt 3, and that no two of the drawn lines meet earlier.
"""

import math

from mhb.figlib import FULL, figure


def g(x):
    return 1 / (1 + x * x)


def caustic(xi):
    t = (1 + xi * xi) ** 2 / (2 * xi)
    return (xi + t * g(xi), t)


GRID = [0.05 + 0.0005 * i for i in range(4000)]
XI0 = min(GRID, key=lambda s: caustic(s)[1])
T = caustic(XI0)[1]
assert abs(XI0 - 1 / math.sqrt(3)) < 1e-3
assert abs(T - 8 / (3 * math.sqrt(3))) < 1e-5 and abs(T - 1.5396) < 1e-4
assert abs(caustic(1 / math.sqrt(3))[0] - math.sqrt(3)) < 1e-12
TMAX = 3.0
STARTS = [-3.6 + 0.2 * i for i in range(43)]
for p in STARTS:
    for q in STARTS:
        if p < q and g(p) > g(q):
            assert (q - p) / (g(p) - g(q)) > T - 1e-6
FOLD = [caustic(s) for s in GRID if caustic(s)[1] <= TMAX]

ALT = ("The plane with a horizontal x axis and a vertical t axis. Lines rise from the x axis and lean to the right, "
       "most strongly the one from x = 0, which has slope 1. Lines from the right of 0 are steeper, so the lines "
       "meet. A shaded region in the form of a cusp opens upward from the point (sqrt 3, 1.54), where a dashed "
       "horizontal line marks the time T.")


@figure("n9-pfo-breaking", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def breaking(c):
    c.region(FOLD, color="series2", k=0.75)
    c.axes(-3, 5, 0, TMAX + 0.15, xlabel="x", ylabel="t", xticks=[-2, 2, 4], yticks=[1, 2], over=0.25, halo=("y1", "y2"))
    for s in STARTS:
        t0 = max(0.0, (-3 - s) / g(s))
        t1 = min(TMAX, (4.9 - s) / g(s))
        if t1 > t0:
            c.segment((s + t0 * g(s), t0), (s + t1 * g(s), t1), color="muted", width=0.45)
    c.segment((0, T), (math.sqrt(3), T), color="series2", width=0.8, dash="dashed")
    c.point((math.sqrt(3), T), color="series2", r=1.8)
    c.label((0, T), "T", pos="left", color="series2", size="scriptsize", gap=3, halo=True)
