"""A8, Chapter 1, fig:rgal-permutation. The rotations of a cube permute its four diagonals.

The cube is [-1, 1]^3 and its diagonals are the lines through d_1 = (1, 1, 1), d_2 = (-1, 1, 1), d_3 = (1, -1, 1)
and d_4 = (1, 1, -1). The program checks that the 24 rotations of the cube (the signed permutation matrices of
determinant 1) act on the diagonals with trivial kernel, that the quarter turn about the vertical axis sends d_1 to
d_2, d_2 to d_4, d_4 to d_3 and d_3 to d_1, and that the third turn about d_1 keeps d_1 and sends d_2 to d_3, d_3 to
d_4 and d_4 to d_2.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

D = np.array([(1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)])
QUARTER = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
THIRD = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])


def act(m):
    """The permutation of the diagonals 0..3 by the matrix m."""
    out = []
    for d in D:
        q = m @ d
        out.append(next(j for j in range(4) if (q == D[j]).all() or (q == -D[j]).all()))
    return tuple(out)


ROTS = [np.diag(s) @ np.eye(3, dtype=int)[list(p)] for p in itertools.permutations(range(3))
        for s in itertools.product((1, -1), repeat=3)]
ROTS = [m for m in ROTS if round(np.linalg.det(m)) == 1]
assert len(ROTS) == 24
assert len({act(m) for m in ROTS}) == 24
assert act(QUARTER) == (1, 3, 0, 2)          # d1 -> d2, d2 -> d4, d3 -> d1, d4 -> d3
assert act(THIRD) == (0, 2, 3, 1)            # d1 fixed, d2 -> d3, d3 -> d4, d4 -> d2
assert (D[3] == D[0] - D[1] - D[2]).all()

ALT = ("Two views of a cube with its four diagonals in four colors, labeled d 1 to d 4 at one end. Left: a curved "
       "arrow above the cube shows the quarter turn about the vertical axis, which permutes the diagonals as the "
       "cycle d 1, d 2, d 4, d 3. Right: the axis along d 1 is extended and a curved arrow round it shows the third "
       "turn, which keeps d 1 and permutes d 2, d 3, d 4 in a cycle.")

COLS = ["series1", "series2", "series3", "series4"]
EYE_AZ, EYE_EL = -4.0, 18.0


def cube(c):
    a, e = math.radians(EYE_AZ), math.radians(EYE_EL)
    eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    for p in itertools.product((-1, 1), repeat=3):
        for k in range(3):
            if p[k] == -1:
                q = list(p)
                q[k] = 1
                others = [j for j in range(3) if j != k]
                seen = any(p[j] * eye[j] > 0 for j in others)
                c.segment3(p, q, color="ink" if seen else "muted", width=0.6 if seen else 0.45,
                           dash="solid" if seen else "dashed")
    for i, d in enumerate(D):
        c.segment3(-d, d, color=COLS[i], width=1.0)
        q = c.camera.project(d)
        ang = {0: -10, 2: 185}.get(i, round(math.degrees(math.atan2(q[1], q[0]))))
        c.label(d, f"d_{i + 1}", pos=ang, color=COLS[i], size="footnotesize", gap=9.0 if i == 2 else 2.2)


def turn(c, axis, center, rho, a0, a1):
    u = np.asarray(axis, float) / np.linalg.norm(axis)
    a = np.cross(u, [0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    pts = [np.asarray(center) + rho * (math.cos(t) * a + math.sin(t) * b)
           for t in np.radians(np.linspace(a0, a1, 40))]
    c.path(pts, color="ink", width=0.8, arrow="->")


@figure("a8-rgal-permutation", size=(FULL, 2.4), panels=2, view=(EYE_AZ, EYE_EL), alt=ALT)
def permutation(left, right):
    for c in (left, right):
        cube(c)
    left.segment3((0, 0, -1.0), (0, 0, 1.9), color="muted", width=0.5, dash="dashed")
    turn(left, (0, 0, 1), (0, 0, 1.65), 0.6, -60, 80)
    left.label((0, 0, -1.9), r"(d_1\ d_2\ d_4\ d_3)", pos="center", size="footnotesize")
    right.segment3(-1.1 * D[0], 1.9 * D[0], color="muted", width=0.5, dash="dashed")
    turn(right, D[0], 1.65 * D[0], 0.4, -30, 200)
    right.label((0, 0, -1.9), r"(d_2\ d_3\ d_4)", pos="center", size="footnotesize")
