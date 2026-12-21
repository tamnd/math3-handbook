"""C5, Chapter 10, fig:jll-net. A net of the unit circle for eps = 0.5: m = 12 equally spaced points, with
m = floor(pi / asin(eps/2)) the largest number whose neighbours stay at least eps apart. Left: the discs of radius
eps around the points cover the circle. Right: the discs of radius eps/2 around the points are disjoint and lie in
the disc of radius 1 + eps/2, which gives the bound (1 + 2/eps)^2 = 25 of Section 10.5. The program checks the
separation, the covering, the bound and the area count."""

import math

import numpy as np

from mhb.figlib import FILL, FULL, figure

EPS = 0.5
M = math.floor(math.pi / math.asin(EPS / 2))
P = np.array([(math.cos(2 * math.pi * i / M), math.sin(2 * math.pi * i / M)) for i in range(M)])
SEP = min(np.linalg.norm(P[i] - P[j]) for i in range(M) for j in range(i + 1, M))
A = np.linspace(0, 2 * math.pi, 10000, endpoint=False)
COVER = max(np.linalg.norm(P - (math.cos(a), math.sin(a)), axis=1).min() for a in A)
assert M == 12 and SEP >= EPS and COVER < EPS
assert (1 + 2 / EPS) ** 2 == 25 and M <= 25
assert M * (EPS / 2) ** 2 <= (1 + EPS / 2) ** 2      # the areas of the small discs fit in the large disc
assert round(SEP, 3) == 0.518 and round(COVER, 3) == 0.261

ALT = ("Two panels with the unit circle and twelve points on it, equally spaced. Left: a light disc of radius 0.5 "
       "around each point; together the discs cover the whole circle. Right: smaller discs of radius 0.25 around "
       "the points, which do not overlap, all inside a dashed circle of radius 1.25.")


@figure("c5-jll-net", size=(FULL, 2.4), panels=2, alt=ALT)
def net(a, b):
    for c in (a, b):
        c.view(-1.6, 1.6, -1.6, 1.6)
        c.circle((0, 0), 1, color="ink", width=0.8)
    for p in P:
        a.circle(p, EPS, color="accent", width=0.3, fill="accent!10", layer=FILL)
        b.circle(p, EPS / 2, color="accent", width=0.4, fill="accent!20", layer=FILL)
        a.point(p, r=1.4)
        b.point(p, r=1.4)
    b.circle((0, 0), 1 + EPS / 2, color="ink", width=0.6, dash="dashed")
    a.caption = r"discs of radius $\varepsilon$ cover the circle"
    b.caption = r"discs of radius $\varepsilon/2$ are disjoint"
