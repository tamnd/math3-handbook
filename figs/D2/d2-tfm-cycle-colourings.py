"""D2, Chapter 6, fig:tfm-cycle-colourings. A proper colouring of the cycle C_5 and its closed walk in the triangle.

The method: the colouring is (0, 1, 0, 1, 2) on v_1, ..., v_5. The program checks that the colours of the two ends of
each of the five edges differ, so the walk 0, 1, 0, 1, 2, 0 uses edges of the triangle, and that the number of
proper colourings with 3 colours, counted over all 3^5 colour lists, is 30 = 2^5 - 2.
"""

import math
from itertools import product

from mhb.figlib import WIDE, figure, style, tint

COL = [0, 1, 0, 1, 2]
n = len(COL)
assert all(COL[i] != COL[(i + 1) % n] for i in range(n))
assert sum(all(f[i] != f[(i + 1) % n] for i in range(n)) for f in product(range(3), repeat=n)) == 30 == 2 ** 5 - 2
SER = ["series1", "series2", "series3"]

ALT = ("Left: a pentagon with the vertices v1 to v5, coloured with three colours so that neighbours differ; v1 is "
       "marked. Right: a triangle whose corners are the three colours, with the numbered steps of the closed walk "
       "through the colours of v1, v2, v3, v4, v5 and back to v1.")


@figure("d2-tfm-cycle-colourings", size=(4.75, 1.9), alt=ALT)
def cycle(c):
    pts = [(math.cos(math.radians(90 - 72 * i)), math.sin(math.radians(90 - 72 * i))) for i in range(n)]
    for i in range(n):
        c.segment(pts[i], pts[(i + 1) % n], color="ink", width=style.VECTOR)
    for i, p in enumerate(pts):
        c.circle(p, 0.17, color="ink", width=style.VECTOR, fill=tint(SER[COL[i]], 0.4), closed=True)
        ang = 90 - 72 * i
        c.label((1.25 * p[0], 1.25 * p[1]), f"v_{i + 1}", pos=ang, size="footnotesize")
    c.circle(pts[0], 0.26, color="ink", width=style.CTRL, closed=True)
    tri = {0: (3.4, -0.8), 1: (5.4, -0.8), 2: (4.4, 0.9)}
    names = ["\\text{colour } 1", "\\text{colour } 2", "\\text{colour } 3"]
    for s, t in [(0, 1), (1, 2), (2, 0)]:
        c.segment(tri[s], tri[t], color="light", width=style.CURVE)
    for k, p in tri.items():
        c.circle(p, 0.2, color="ink", width=style.VECTOR, fill=tint(SER[k], 0.4), closed=True)
        c.label(p, names[k], pos="below" if k < 2 else "above", size="footnotesize", gap=9 if k < 2 else 9.5)
    walk = COL + [COL[0]]
    steps = list(zip(walk, walk[1:]))
    uses = {}
    for s, t in steps:
        uses[frozenset((s, t))] = uses.get(frozenset((s, t)), 0) + 1
    seen = {}
    for step, (s, t) in enumerate(steps):
        key = frozenset((s, t))
        j = seen.get(key, 0)
        seen[key] = j + 1
        lanes = uses[key]
        lo, hi = sorted((s, t))
        ex, ey = tri[hi][0] - tri[lo][0], tri[hi][1] - tri[lo][1]
        L = math.hypot(ex, ey)
        nx, ny = -ey / L, ex / L
        sh = 0.2 * (j - (lanes - 1) / 2)
        ps, pt = tri[s], tri[t]
        ux, uy = (pt[0] - ps[0]) / L, (pt[1] - ps[1]) / L
        a = (ps[0] + 0.3 * ux + sh * nx, ps[1] + 0.3 * uy + sh * ny)
        b = (pt[0] - 0.3 * ux + sh * nx, pt[1] - 0.3 * uy + sh * ny)
        c.arrow(a, b, color="ink")
        f = 0.3 + 0.4 * j / max(1, lanes - 1) if lanes > 1 else 0.5
        mid = (a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]))
        c.label(mid, str(step + 1), pos="center", size="scriptsize", color="ink", halo=True)
