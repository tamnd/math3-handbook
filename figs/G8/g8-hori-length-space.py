"""G8, Chapter 6, fig:hori-length-space.

Midpoints on the surface of the cube [0, 1]^3, with x = (1/2, 0, 1/2) in the middle of the face y = 0 and the corner
y = (1, 1, 1) of the opposite face. Unfold the faces y = 0 and x = 1 to the rectangle [0, 2] x [0, 1]. The path is the
segment from (1/2, 1/2) to (2, 1), of the length sqrt(10)/2 = 1.581. The points of the levels 1, 2 and 3 divide it into
2, 4 and 8 equal parts.

The program checks that no path over the other pairs of faces is shorter: the unfolded segments over the top have the
same length by symmetry, and those over three faces are longer.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

A, B = np.array([0.5, 0.5]), np.array([2.0, 1.0])
assert f"{np.linalg.norm(B - A):.3f}" == "1.581" and abs(np.linalg.norm(B - A) - math.sqrt(10) / 2) < 1e-12
# over the front, the bottom or the far side, and then another face: the corner has the offsets below from x
assert min(math.hypot(1.5, 1.5), math.hypot(2.0, 0.5), math.hypot(0.5, 2.5)) > 1.6


def cube(p):
    """The point of the cube that lies at p in the unfolded faces."""
    return np.array([p[0], 0, p[1]]) if p[0] <= 1 else np.array([1, p[0] - 1, p[1]])


def at(t):
    return cube(A + t * (B - A))


FOLD = (1 - A[0]) / (B - A)[0]
FACES = (([(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], 0.82), ([(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 0.7),
         ([(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 0.9))
ALT = ("Three pictures of a cube with a point x in the middle of the front face and a corner y at the back. One, three "
       "and seven dots lie between them on the front face and the right face. The last picture has the path too.")


@figure("g8-hori-length-space", size=(FULL, 1.9), panels=3, share=True, view=(-52, 24), alt=ALT)
def picture(a, b, c):
    for ax, n in ((a, 2), (b, 4), (c, 8)):
        for face, k in FACES:
            ax.path(face, color="muted", width=0.7, closed=True, fill=tint("light", k - 0.5))
        if n == 8:
            ax.path([at(0), at(FOLD), at(1)], color="accent", width=1.1)
        for j in range(1, n):
            ax.point(at(j / n), color="accent", r=1.5)
        ax.point(at(0), "x", pos="left")
        ax.point(at(1), "y", pos="right")
