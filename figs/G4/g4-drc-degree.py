"""G4, Chapter 10, fig:drc-degree.

Two panels for the map F of the circle with the lift f(theta) = 2 theta + 4 sin(theta - 1) + 4 sin 1, so
f(2 pi) = f(0) + 4 pi and deg F = 2. Its derivative 2 + 4 cos(theta - 1) is negative for cos(theta - 1) < -1/2,
so the graph turns down once.
(a) The graph over [0, 2 pi] with the horizontal lines at q = 2 pi - 1.2 and q + 2 pi; the crossings are filled where
f' > 0 and hollow where f' < 0. (b) The domain circle with the same four preimages and their signs.

The program finds the preimages of q modulo 2 pi by sign changes of f - q - 2 pi m for m = 0, 1, 2 on 4000 steps,
refined by bisection. It checks that there are four, with three signs +1 and one -1, that the signed count is 2,
and that the critical values f(theta_c), at cos(theta_c - 1) = -1/2, lie at least 1 from q modulo 2 pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TWO_PI = 2 * math.pi
Q = TWO_PI - 1.2


def f(t):
    return 2 * t + 4 * math.sin(t - 1) + 4 * math.sin(1)


def df(t):
    return 2 + 4 * math.cos(t - 1)


def crossings(y, m=4000):
    ts = np.linspace(0, TWO_PI, m + 1)
    out = []
    for a, b in zip(ts[:-1], ts[1:]):
        if (f(a) - y) * (f(b) - y) < 0:
            ga = f(a) - y
            for _ in range(60):
                c = 0.5 * (a + b)
                if (f(c) - y) * ga > 0:
                    a = c
                else:
                    b = c
            t = 0.5 * (a + b)
            out.append((t, 1 if df(t) > 0 else -1))
    return out


LEVELS = {Q + m * TWO_PI: crossings(Q + m * TWO_PI) for m in range(-1, 3)}
PRE = [p for ps in LEVELS.values() for p in ps]
assert len(PRE) == 4 and sorted(s for _, s in PRE) == [-1, 1, 1, 1] and sum(s for _, s in PRE) == 2
assert len(LEVELS[Q]) == 1 and len(LEVELS[Q + TWO_PI]) == 3
for t in (1 + 2 * math.pi / 3, 1 + 4 * math.pi / 3):
    assert abs(df(t)) < 1e-12
    v = (f(t) - Q + math.pi) % TWO_PI - math.pi
    assert abs(v) > 1
ALT = ("Two panels. On the left, the graph of a function that rises from 0 to 4 pi, with one stretch where "
       "it goes down. A dashed line at a height q meets it once, and a dashed line at height q plus 2 pi meets "
       "it three times: rising, falling, rising. On the right, a circle with the four preimage points, three "
       "marked plus and one marked minus, and the sum 2 in the middle.")
COL = {Q: "series1", Q + TWO_PI: "series2"}


@figure("g4-drc-degree", size=(FULL, 2.6), panels=2, share=False, ratios=(1.5, 1), alt=ALT)
def degree(a, b):
    a.axes(0, TWO_PI, 0, 2 * TWO_PI + 1, xlabel=r"\theta", ylabel=r"f(\theta)", xticks=(0, math.pi, TWO_PI),
           xticklabels=("0", r"\pi", r"2\pi"), yticks=(Q, Q + TWO_PI),
           yticklabels=("q", r"q + 2\pi"))
    ts = np.linspace(0, TWO_PI, 401)
    a.path([(t, f(t)) for t in ts], color="ink", width=1.3)
    for y, col in COL.items():
        a.segment((0, y), (TWO_PI, y), color=col, width=0.9, dash="dashed")
        for t, s in LEVELS[y]:
            a.point((t, y), color=col, hollow=s < 0, r=2.2)
    b.view(-1.6, 1.6, -1.6, 1.6)
    b.circle((0, 0), 1, color="ink", width=0.9)
    for y, col in COL.items():
        for t, s in LEVELS[y]:
            q = (math.cos(t), math.sin(t))
            b.point(q, color=col, hollow=s < 0, r=2.2)
            b.label((1.3 * q[0], 1.3 * q[1]), "+" if s > 0 else "-", pos="center", color=col)
    b.text((0, 0), r"$+1 + 1 - 1 + 1 = 2$", pos="center", size="footnotesize")
