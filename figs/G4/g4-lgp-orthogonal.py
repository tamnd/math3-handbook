"""G4, Chapter 12, fig:lgp-orthogonal.

The two components of the orthogonal groups. (a) O(2) acting on the frame (e_1, e_2). The top row shows the images
under the rotations by 0, pi/2, pi and 3 pi/2, the bottom row the images under the reflections in the lines at the
angles 0, pi/4, pi/2 and 3 pi/4. Each frame carries a small arc from its first vector toward its second: it turns
counterclockwise in the top row and clockwise in the bottom row. (b) O(3) acting on (e_1, e_2, e_3): the frame
A e_i for the rotation A = R(n, 0.7) with n proportional to (2, 1, 1), drawn at the left, and the frame D A e_i with
D = diag(1, 1, -1), drawn at the right.

The program checks that the rotations have determinant 1 and the reflections -1, that the sign of the cross product
of the first and second vector matches the determinant in the plane, and that det(DA) = -1 in space, so the frame
(A e_1, A e_2, A e_3) is right-handed and (DA e_1, DA e_2, DA e_3) is left-handed. The camera of (b) is chosen
so that each of the six arrows has a drawn length of at least 0.6.
"""

import math

import numpy as np

from g4kit import Scene, rotation
from mhb.figlib import FULL, Camera, figure


def rot2(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def ref2(t):
    """The reflection in the line at the angle t."""
    return np.array([[math.cos(2 * t), math.sin(2 * t)], [math.sin(2 * t), -math.cos(2 * t)]])


ROWS = [[rot2(k * math.pi / 2) for k in range(4)], [ref2(k * math.pi / 4) for k in range(4)]]
for row, sign in zip(ROWS, (1, -1)):
    for M in row:
        assert np.allclose(M.T @ M, np.eye(2)) and abs(np.linalg.det(M) - sign) < 1e-12
        c = M[0, 0] * M[1, 1] - M[1, 0] * M[0, 1]
        assert c * sign > 0
N = np.array([2.0, 1.0, 1.0]) / math.sqrt(6)
A = rotation(N, 0.7)
D = np.diag([1.0, 1.0, -1.0])
assert abs(np.linalg.det(A) - 1) < 1e-12 and abs(np.linalg.det(D @ A) + 1) < 1e-12
assert np.cross(A[:, 0], A[:, 1]) @ A[:, 2] > 0 and np.cross((D @ A)[:, 0], (D @ A)[:, 1]) @ (D @ A)[:, 2] < 0
GAP = 3.0
CAM = Camera(-30, 12)
assert min(np.linalg.norm(CAM.project(M[:, k])) for M in (A, D @ A) for k in range(3)) > 0.6
ALT = ("Two panels. On the left, two rows of four small pairs of arrows. In the top row the pairs are turned "
       "copies of one pair, and a small arc in each turns counterclockwise from the first arrow to the second. In "
       "the bottom row the pairs are mirror images, and the arc turns clockwise. On the right, two frames of three "
       "arrows in space, the second the mirror image of the first in a horizontal plane.")


def turn(M, c, r=0.38):
    """The arc from the first vector of M toward the second, of radius r about c."""
    a0 = math.atan2(M[1, 0], M[0, 0])
    s = 1 if np.linalg.det(M) > 0 else -1
    return [c + r * np.array([math.cos(a0 + s * u), math.sin(a0 + s * u)]) for u in np.linspace(0.15, 1.35, 20)]


@figure("g4-lgp-orthogonal", size=(FULL, 2.3), panels=2, ratios=(1.45, 1), share=False, alt=ALT)
def orthogonal(a, b):
    for i, row in enumerate(ROWS):
        col = "series1" if i == 0 else "series2"
        for j, M in enumerate(row):
            c = np.array([j * GAP, -i * GAP])
            a.arrow(c, c + M[:, 0], color=col, width=0.9)
            a.arrow(c, c + 0.75 * M[:, 1], color=col, width=0.6)
            a.path(turn(M, c), color="ink", width=0.45, arrow="->")
            a.point(c, r=1.0)
    a.label((-1.25, 0), r"SO(2)", pos="left", color="series1", size="footnotesize")
    a.label((-1.25, -GAP), r"O(2) \setminus SO(2)", pos="left", color="series2", size="footnotesize")
    a.label(ROWS[0][0][:, 0], r"\mathbf{e}_1", pos="right", color="series1", size="footnotesize")
    a.label(0.75 * ROWS[0][0][:, 1], r"\mathbf{e}_2", pos="above", color="series1", size="footnotesize")
    b.camera = CAM
    s = Scene(b)
    left, right = np.array([0.0, -1.3, 0.0]), np.array([0.0, 1.3, 0.0])
    for o, M, col in ((left, A, "series1"), (right, D @ A, "series2")):
        for k in range(3):
            s.arrow(o, o + M[:, k], color=col, width=0.9 if k == 0 else 0.6)
    s.draw()
    for o, M, col, name in ((left, A, "series1", "A"), (right, D @ A, "series2", "DA")):
        for k in range(3):
            b.label(o + 1.12 * M[:, k], rf"{name}\mathbf{{e}}_{k + 1}", pos="center", color=col, size="scriptsize", halo=True)
        b.point(o, r=1.0)
