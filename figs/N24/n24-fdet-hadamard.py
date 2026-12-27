"""N24, Chapter 2, fig:fdet-hadamard. A parallelepiped and the box with edges of the same lengths.

The edges are u = (2, 0, 0), v = (1, 1.6, 0) and w = (0.6, 0.5, 1.3). The program checks the volume 4.16 and the
product of the three lengths, 5.7229. An edge is hidden if its two faces both turn away from the eye.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

E = np.array([(2, 0, 0), (1, 1.6, 0), (0.6, 0.5, 1.3)], float)
L = np.linalg.norm(E, axis=1)
B = np.diag(L)
assert abs(np.linalg.det(E) - 4.16) < 1e-9 and abs(np.prod(L) - 5.7229) < 1e-4
VIEW = (-62, 20)
EYE = Camera(*VIEW).eye

ALT = ("Left: a slanted box with three arrows u, v and w from one corner; w leans over the base. Below it stands "
       "volume 4.16. Right: an upright box with arrows of the same three lengths at right angles; below it stands "
       "volume 5.72. Hidden edges are dotted.")


def solid(c, e):
    corner = {(i, j, k): i * e[0] + j * e[1] + k * e[2] for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    front = {}
    for a in range(3):
        n = np.cross(e[(a + 1) % 3], e[(a + 2) % 3])
        n = n * np.sign(n @ e[a])                       # points to the side of the face with the coordinate 1
        front[a, 1], front[a, 0] = n @ EYE > 0, n @ EYE < 0
    hidden = 0
    for p in corner:
        for a in range(3):
            if p[a]:
                continue
            q = tuple(1 if i == a else p[i] for i in range(3))
            seen = any(front[b, p[b]] for b in range(3) if b != a)
            hidden += not seen
            if p == (0, 0, 0):
                continue
            c.segment3(corner[p], corner[q], color="ink" if seen else "muted", width=0.7,
                       dash="solid" if seen else "dotted")
    assert hidden == 3
    base = [corner[0, 0, 0], corner[1, 0, 0], corner[1, 1, 0], corner[0, 1, 0]]
    c.polygon3(base, fill="series1", k=0.88, opacity=0.8, edge=None)
    for a, col in enumerate(("series1", "series2", "series3")):
        c.arrow3((0, 0, 0), e[a], color=col, width=1.3)
    return corner


@figure("n24-fdet-hadamard", size=(FULL * 0.82, 2.3), panels=2, view=VIEW, alt=ALT)
def hadamard(a, b):
    for c, e, vol in ((a, E, "4.16"), (b, B, "5.72")):
        solid(c, e)
        c.label(e[0] * 0.6, "u", pos="below", size="footnotesize", color="series1", gap=3)
        c.label(e[1] * 0.62, "v", pos="above left", size="footnotesize", color="series2", gap=3)
        c.label(e[2] * 0.6, "w", pos="left", size="footnotesize", color="series3", gap=3)
        low = np.array([0, 0, -0.65 if c is a else -0.32])
        c.label(e[0] * 0.75 + low, rf"\text{{volume }} {vol}", pos="below", size="footnotesize")
