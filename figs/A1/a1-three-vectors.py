"""A1, Chapter 1, fig:three-vectors.

A third vector in R^3, in two panels: w3 = w1 + w2 lies in the plane spanned by w1 and w2, and e3 = (0, 0, 1)
does not, so it adds a new direction.

The method: the plane of w1 = (1, 0, 1) and w2 = (0, 1, 1) is x + y - z = 0 with normal N = w1 x w2 = (-1, -1, 1).
The program checks N . w3 = 0 and N . e3 != 0, and drops e3 to the plane along N to find the foot (1/3, 1/3, 2/3).
"""

import numpy as np

from mhb.figlib import figure

W1, W2 = np.array([1, 0, 1]), np.array([0, 1, 1])
W3 = W1 + W2
E3 = np.array([0, 0, 1])
N = np.cross(W1, W2)
assert tuple(N) == (-1, -1, 1) and N @ W3 == 0 and N @ E3 != 0
FOOT = E3 - (E3 @ N) / (N @ N) * N
assert np.allclose(FOOT, (1 / 3, 1 / 3, 2 / 3)) and abs(N @ FOOT) < 1e-12
O = np.zeros(3)
VIEW = (-60, 20)
EYE = np.array([np.cos(np.radians(20)) * np.cos(np.radians(-60)), np.cos(np.radians(20)) * np.sin(np.radians(-60)),
                np.sin(np.radians(20))])
assert N @ EYE > 0          # the eye is on the side of e3, so e3 stands in front of the plane
PLANE = [s * W1 + t * W2 for s, t in [(-0.6, -0.6), (1.45, -0.6), (1.45, 1.45), (-0.6, 1.45)]]


ALT = ("Both panels show axes x, y, z and a shaded slanted plane with arrows w1 and w2. (a) A bold arrow w3 to the "
       "far corner of the dashed parallelogram on w1 and w2. (b) A bold arrow e3 up the z axis, with a dashed "
       "segment from its tip to a dot on the plane.")


@figure("a1-three-vectors", size=(4.25, 2.1), panels=2, view=VIEW, alt=ALT)
def third(a, b):
    for c in (a, b):
        c.axes3((2.0, 3.0, 2.6))
        c.polygon3(PLANE, k=0.88, edge="accent")
        # the labels sit on the plane, so each has a halo where an edge of the plane passes behind it
        c.arrow3(O, W1)
        c.label(W1, r"\mathbf{w}_1", pos="below right", halo=True)
        c.arrow3(O, W2)
        c.label(W2, r"\mathbf{w}_2", pos="above left", halo=True)
    a.segment3(W1, W3, color="muted", width=0.5, dash="dashed")
    a.segment3(W2, W3, color="muted", width=0.5, dash="dashed")
    a.arrow3(O, W3, color="accent", width=1.2)
    a.label(W3, r"\mathbf{w}_3", pos="above", color="accent", halo=True)
    a.caption = r"$\mathbf{w}_3$ in the plane"
    b.segment3(E3, FOOT, color="muted", width=0.5, dash="dashed")
    b.point(FOOT, r=1.2)
    b.arrow3(O, E3, color="accent", width=1.2, label=r"\mathbf{e}_3", pos="left")
    b.caption = r"$\mathbf{e}_3$ off the plane"
