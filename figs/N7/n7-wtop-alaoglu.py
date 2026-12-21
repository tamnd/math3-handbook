"""N7, Chapter 7, fig:wtop-alaoglu. The dual ball of the Euclidean plane inside a product of three intervals.

A functional f on R^2 with the Euclidean norm is f(x) = a x_1 + b x_2, of the norm sqrt(a^2 + b^2). The map
f -> (f(e_1), f(e_2), f(e_1 + e_2)) = (a, b, a + b) sends the dual ball into [-1, 1] x [-1, 1] x [-sqrt 2, sqrt 2],
since |f(x)| <= |x|. The image is the flat elliptic disc {(a, b, a + b) : a^2 + b^2 <= 1} in the plane p_3 = p_1 + p_2.
The program checks that the boundary of the disc lies in the box and touches the faces p_3 = +- sqrt 2.
"""

import math

import numpy as np

from mhb.figlib import figure

R2 = math.sqrt(2)
TS = np.linspace(0, 2 * math.pi, 145)
RIM = [np.array([math.cos(t), math.sin(t), math.cos(t) + math.sin(t)]) for t in TS]
for p in RIM:
    assert abs(p[0]) <= 1 + 1e-15 and abs(p[1]) <= 1 + 1e-15 and abs(p[2]) <= R2 + 1e-15
    assert abs(p[2] - p[0] - p[1]) < 1e-15
assert abs(max(p[2] for p in RIM) - R2) < 1e-3
BOX = [np.array([x, y, z]) for x in (-1, 1) for y in (-1, 1) for z in (-R2, R2)]
EDGES = [(p, q) for i, p in enumerate(BOX) for q in BOX[i + 1:] if np.sum(p != q) == 1]
assert len(EDGES) == 12

ALT = ("A box in space, the product of the intervals from -1 to 1, -1 to 1 and -sqrt 2 to sqrt 2, drawn by its "
       "twelve edges. Inside it a tilted, shaded elliptic disc: the image of the dual ball. Its rim touches the top "
       "face and the bottom face of the box at one point each.")


@figure("n7-wtop-alaoglu", size=(3.2, 2.9), view=(35, 20), alt=ALT)
def alaoglu(c):
    for p, q in EDGES:
        c.segment3(p, q, color="muted", width=0.5)
    c.polygon3(RIM[:-1], fill="accent", k=0.6, opacity=0.7, edge="accent", width=0.9)
    c.label(np.array([0.0, 1.0, -R2]), "p_1", pos="below right", size="scriptsize", color="muted")
    c.label(np.array([1.0, 0.0, -R2]), "p_2", pos="below left", size="scriptsize", color="muted")
    c.label(np.array([1.0, -1.0, 0.0]), "p_3", pos="left", size="scriptsize", color="muted")
    c.point(-np.array([1 / R2, 1 / R2, R2]), r=1.4, color="accent")
    top = np.array([1 / R2, 1 / R2, R2])
    c.point(top, r=1.4, color="accent")
