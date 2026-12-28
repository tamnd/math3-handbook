"""G14, Chapter 8, fig:cohb-first-order. Three open sets and the vector fields on their overlaps."""

import numpy as np

from mhb.figlib import figure

R, D = 1.65, 1.05
CENTRES = [(D * np.cos(a), D * np.sin(a)) for a in (np.pi / 2 + np.array([2, 0, -2]) * np.pi / 3)]
# The vector fields D_12, D_23 and their sum D_13, as the cocycle condition asks.
FIELDS = {1: np.array([0.34, 0.16]), 2: np.array([0.10, -0.32])}
FIELDS[3] = FIELDS[1] + FIELDS[2]
# The three circles have a common part, and the origin lies in it.
assert all(np.hypot(*p) < R for p in CENTRES)

ALT = ("Three round open sets U_1 at the lower left, U_2 at the top and U_3 at the lower right. Each two of them "
       "overlap, and all three have a common part. Arrows mark the vector field D_12 on the overlap of U_1 and U_2, "
       "D_23 on the overlap of U_2 and U_3, and their sum D_13 on the overlap of U_1 and U_3.")


@figure("g14-cohb-first-order", size=(3.7, 2.9), alt=ALT)
def first(c):
    t = np.linspace(0, 2 * np.pi, 121)
    for i, (x, y) in enumerate(CENTRES):
        c.region(np.stack([x + R * np.cos(t), y + R * np.sin(t)], axis=1)[:-1], color="muted", k=0.93)
    for i, (x, y) in enumerate(CENTRES):
        c.circle((x, y), R, color="ink", width=0.9)
        n = np.hypot(x, y)
        c.label((x * (1 + 0.95 / n), y * (1 + 0.95 / n)), f"U_{i + 1}", pos="center", size="small")
    for (i, j), k in (((0, 1), 1), ((1, 2), 2), ((0, 2), 3)):
        m = 0.5 * (np.array(CENTRES[i]) + np.array(CENTRES[j]))
        m = m / np.hypot(*m) * 1.02
        n = np.array([-m[1], m[0]]) if k != 3 else np.array([m[1], -m[0]])
        d = FIELDS[k]
        for s in (-0.27, 0.27):
            p = m + s * n / np.hypot(*n)
            c.arrow(tuple(p - d / 2), tuple(p + d / 2), color=f"series{k}", width=1.1)
        c.label(tuple(m * 2.35), f"D_{{{i + 1}{j + 1}}}", pos="center", size="small", color=f"series{k}")
