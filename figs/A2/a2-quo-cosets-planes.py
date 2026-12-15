"""A2, Chapter 2, fig:quo-cosets-planes. The cosets of a plane in R^3 are the parallel planes.

W is the plane z = 0. The cosets v + W are the planes z = c, drawn for c = 0, 1 and 2 as squares. The vector v =
(0.6, -0.4, 1) and the vector v' = v + w with w = (-1.2, 1.0, 0) in W end on the same plane z = 1, so they name the
same coset. The program checks that v' - v lies in W and that the third coordinate is the only thing the coset keeps.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

H = 1.25
LEVELS = [(0.0, "ink"), (1.0, "series1"), (2.0, "series2")]
V = np.array([0.6, -0.4, 1.0])
Wv = np.array([-1.2, 1.0, 0.0])
V2 = V + Wv
assert Wv[2] == 0 and V2[2] == V[2]


def square(z):
    return [(-H, -H, z), (H, -H, z), (H, H, z), (-H, H, z)]


ALT = ("Three horizontal squares, one above the other, stand for the plane W through the origin and two planes "
       "parallel to it. Two arrows from the origin, v and v prime, end at different points of the middle plane, "
       "labelled v + W. The top plane is labelled 2v + W.")


@figure("a2-quo-cosets-planes", size=(WIDE, 2.7), view=(-58, 20), alt=ALT)
def planes(c):
    for z, col in LEVELS:
        c.polygon3(square(z), fill=col if col != "ink" else "muted", k=0.86, edge=col)
    c.arrow3((0, 0, 0), V, color="series1", label="v", pos="right")
    c.arrow3((0, 0, 0), V2, color="series1", label="v'", pos="left")
    c.segment3(V, V2, color="series1", width=style.CTRL, dash="dashed")
    c.label((H, H, 0.0), "W", pos="right")
    c.label((H, H, 1.0), "v + W", pos="right", color="series1")
    c.label((H, H, 2.0), "2v + W", pos="right", color="series2")
