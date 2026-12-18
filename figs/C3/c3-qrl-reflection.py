"""C3, Chapter 4, fig:qrl-reflection. The two Householder reflections that send x = (3, 1) to the first axis.

The program computes, for each image y = +||x|| e1 and y = -||x|| e1, the normal v = x - y and the reflection
H = I - 2 v v^T / (v^T v). It checks that H x = y, that H is symmetric and orthogonal, that the normals are
(3 - sqrt 10, 1) and (3 + sqrt 10, 1) as the caption says, and that x lies on the arc of radius sqrt 10 that the
figure draws from angle 0 to 180 degrees. The mirror of H is the line through 0 orthogonal to v."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X = np.array([3.0, 1.0])
NX = math.sqrt(10)
assert abs(np.linalg.norm(X) - NX) < 1e-15
CASES = {}
for sign, col in ((1, "muted"), (-1, "accent")):
    y = np.array([sign * NX, 0.0])
    v = X - y
    H = np.eye(2) - 2 * np.outer(v, v) / (v @ v)
    assert np.allclose(H @ X, y) and np.allclose(H, H.T) and np.allclose(H @ H.T, np.eye(2))
    CASES[sign] = (y, v, col)
assert np.allclose(CASES[1][1], (3 - NX, 1)) and np.allclose(CASES[-1][1], (3 + NX, 1))
ANG = math.degrees(math.atan2(1, 3))
assert 0 < ANG < 180

ALT = ("The vector x = (3, 1) in the plane, drawn in black from the origin. An arc of radius root 10 runs from the "
       "point (root 10, 0) on the right through x to the point (-root 10, 0) on the left. The image on the right is "
       "a grey arrow, and its mirror, a grey dashed line, is almost horizontal. The image on the left is an accent "
       "arrow, and its mirror, an accent dashed line, is almost vertical.")


def mirror(v, r):
    """The segment of length 2r through 0 orthogonal to v."""
    d = np.array([-v[1], v[0]]) / np.linalg.norm(v)
    return [tuple(-r * d), tuple(r * d)]


@figure("c3-qrl-reflection", size=(WIDE, 2.2), alt=ALT)
def reflection(c):
    c.axes(-4.2, 4.2, -1.2, 3.6, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c.arc((0, 0), NX, 0, 180, color="muted", width=0.5)
    for sign in (1, -1):
        y, v, col = CASES[sign]
        c.segment(*mirror(v, 3.4 if sign < 0 else 2.4), color=col, width=0.8, dash="dashed")
        c.arrow((0, 0), tuple(y), color=col, width=0.9)
    c.arrow((0, 0), tuple(X), color="ink", width=1.0)
    c.label(tuple(X), "x", pos="above right", gap=2)
    c.label(tuple(CASES[1][0]), r"+\lVert x \rVert e_1", pos="below", size="footnotesize", color="muted", gap=4)
    c.label(tuple(CASES[-1][0]), r"-\lVert x \rVert e_1", pos="below", size="footnotesize", color="accent", gap=4)
