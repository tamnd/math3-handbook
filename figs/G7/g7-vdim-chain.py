"""G7, Chapter 4, fig:vdim-chain. A chain of length 3 in space: point, curve, surface, A^3.

The surface is z = 2xy/5, the curve is (t, t^2, 2t^3/5), and the point belongs to t = 0.7. Both sets are graphs, so they
are irreducible. The program checks that the curve lies on the surface.
"""

import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import BACK, tint

K = 0.4
T = np.linspace(-1, 1, 81)
CURVE = np.column_stack([T, T**2, K * T**3])
assert np.allclose(CURVE[:, 2], K * CURVE[:, 0] * CURVE[:, 1])
P = np.array([0.7, 0.49, K * 0.343])

ALT = ("A curved surface S in a box that stands for space. A curve C runs on the surface, and a point p lies on the "
       "curve.")

G = np.linspace(-1, 1, 13)


@figure("g7-vdim-chain", size=(WIDE * 0.75, 2.2), view=(-62, 32), alt=ALT)
def chain(c):
    b, h = 1.12, 0.62
    far = np.array([-b, b, -h])
    for u in (-1, 1):
        for v in (-1, 1):
            for p, q in (((-b, u * b, v * h), (b, u * b, v * h)), ((u * b, -b, v * h), (u * b, b, v * h)),
                         ((u * b, v * b, -h), (u * b, v * b, h))):
                hidden = np.allclose(p, far) or np.allclose(q, far)
                c.segment(p, q, color="muted", width=0.4, dash="dashed" if hidden else "solid",
                          **({"layer": BACK} if hidden else {}))
    cells = [[(x, y, K * x * y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
             for x0, x1 in zip(G, G[1:]) for y0, y1 in zip(G, G[1:])]
    cells.sort(key=lambda q: np.mean(q, axis=0) @ c.camera.eye)
    for q in cells:
        c.region(q, k=0.8, edge=tint("accent", 0.55), width=0.3)
    c.curve(CURVE)
    c.point(P, color="ink", r=2.1)
    c.label(P, "p", pos="below right", gap=4)
    c.label(CURVE[36], "C", pos="above right", gap=5)
    c.label((0.75, -0.75, -K * 0.5625), "S", pos="center")
    c.label((-b, -b, h), r"\mathbb{A}^3", pos="above left", gap=3)
