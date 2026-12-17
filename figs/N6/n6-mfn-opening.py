"""N6, Chapter 4, fig:mfn-opening. Staircases under a graph, cut along the range.

The function f(x) = 1 + sin(3x)/2 + x/4 on [0, 3] has values between about 0.89 and 2.16. The staircase
phi_n = min(n, 2^-n floor(2^n f)) rounds each value down to a multiple of 2^-n, cut off at n. The three panels show
phi_1, phi_2 and phi_3 as shaded steps under the graph. The steps are found on a grid of 3000 cells, and runs of
equal value are merged, so each panel draws only a few dozen corners.

The program checks that phi_1 <= phi_2 <= phi_3 <= f on the grid, and that f - phi_n < 2^-n where f < n.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(3 * x) / 2 + x / 4


def stair(y, n):
    if y >= n:
        return float(n)
    return math.floor(y * 2 ** n) / 2 ** n


M = 3000
XS = [3 * i / M for i in range(M + 1)]
MID = [3 * (i + 0.5) / M for i in range(M)]
for x in MID:
    y = f(x)
    vals = [stair(y, n) for n in (1, 2, 3)]
    assert vals[0] <= vals[1] <= vals[2] <= y
    for n, v in zip((1, 2, 3), vals):
        assert y >= n or y - v < 2 ** -n


def steps(n):
    """The corners of the region under phi_n, with runs of equal value merged."""
    pts = [(0.0, 0.0)]
    i = 0
    while i < M:
        v = stair(f(MID[i]), n)
        j = i
        while j + 1 < M and stair(f(MID[j + 1]), n) == v:
            j += 1
        pts += [(XS[i], v), (XS[j + 1], v)]
        i = j + 1
    return pts + [(3.0, 0.0)]


RUNS = {n: (len(steps(n)) - 2) // 2 for n in (1, 2, 3)}
assert RUNS[1] < RUNS[2] < RUNS[3] < 60, RUNS

ALT = ("Three panels side by side. Each shows the same wavy graph rising from about 1 to 2 over the interval from "
       "0 to 3, with a shaded staircase under it. The staircase on the left has steps of height 1/2, the middle one "
       "steps of height 1/4 and the right one steps of height 1/8, so the staircases fill more of the area under the "
       "graph from left to right.")


@figure("n6-mfn-opening", size=(FULL * 0.95, 1.7), panels=3, aspect="auto", alt=ALT)
def opening(*panels):
    for n, p in zip((1, 2, 3), panels):
        p.axes(0, 3.1, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], over=0.2)
        p.region(steps(n), color="accent", k=0.65, edge="accent", width=0.5)
        p.function(f, 0, 3, n=240, color="ink", width=1.2)
        p.caption = rf"$\varphi_{n}$, steps of height $2^{{-{n}}}$"
