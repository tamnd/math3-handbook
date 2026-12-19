"""A2, Chapter 12, fig:wedge-dependent. u ^ v ^ w is zero exactly when w falls into the plane of u and v.

u = (1.4, 0, 0), v = (0.4, 1.3, 0) and w = (0.3, 0.4, h) for h = 1.2, 0.6 and 0. Then u ^ v ^ w = det[u v w] e1 ^ e2 ^ e3
= 1.82 h e1 ^ e2 ^ e3, so the volume of the box on u, v, w is 2.184, 1.092 and 0. The program checks the three
determinants and draws the six faces of each box.
"""

import numpy as np

from mhb.figlib import FULL, figure

U = np.array([1.4, 0.0, 0.0])
V = np.array([0.4, 1.3, 0.0])
HS = (1.2, 0.6, 0.0)
VOLS = []
for h in HS:
    W = np.array([0.3, 0.4, h])
    VOLS.append(np.linalg.det(np.column_stack([U, V, W])))
assert np.allclose(VOLS, [2.184, 1.092, 0.0])


def faces(u, v, w):
    o = np.zeros(3)
    out = []
    for a, b, c in ((u, v, w), (v, w, u), (w, u, v)):
        out.append([o, a, a + b, b])
        out.append([c, c + a, c + a + b, c + b])
    return out


ALT = ("Three boxes in space on the same base, the parallelogram on u and v in the floor. The third edge w leans "
       "less and less high: the boxes have volume 2.184, then 1.092, and the last one is flat, lying in the floor, "
       "with volume 0.")


@figure("a2-wedge-dependent", size=(FULL, 1.9), panels=3, view=(-62, 24), alt=ALT)
def dependent(*cs):
    for c, h, vol in zip(cs, HS, VOLS, strict=True):
        w = np.array([0.3, 0.4, h])
        for f in faces(U, V, w):
            c.polygon3(f, fill="accent", k=0.8 if h else 0.6, opacity=0.55, edge="muted")
        c.arrow3((0, 0, 0), U, label="u", pos="below")
        c.arrow3((0, 0, 0), V, label="v", pos="right" if h else "above right")
        if h:
            c.arrow3((0, 0, 0), w, color="accent", label="w", pos="left")
        else:
            # In the flat box, w lies between u and v and the box edges start at its tip, so its label
            # goes at the tail, left of the origin.
            c.arrow3((0, 0, 0), w, color="accent")
            c.label((0, 0, 0), "w", pos="left", color="accent")
        c.caption = rf"volume ${abs(vol):.3f}$".replace("0.000", "0")
