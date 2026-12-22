"""G7, Chapter 10, fig:grsm-planes. The two families of planes in the Klein quadric: lines through a, lines in h.

The program computes the Pluecker coordinates of the drawn lines, and checks that any two lines of one picture meet and
that the coordinates of all lines of one picture span a space of dimension 3.
"""

from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

PAIRS = list(combinations(range(4), 2))


def pluecker(p, q):
    a, b = np.append(1.0, p), np.append(1.0, q)
    return np.array([a[i] * b[j] - a[j] * b[i] for i, j in PAIRS])


def meet(p, q):
    return p[0] * q[5] - p[1] * q[4] + p[2] * q[3] + p[3] * q[2] - p[4] * q[1] + p[5] * q[0]


A = np.zeros(3)
DIR = []
for e, n, s in ((6, 5, 14), (46, 4, 50)):
    for i in range(n):
        t = np.radians(s + 180 * i / n if e < 20 else s + 360 * i / n)
        DIR.append(np.array([np.cos(np.radians(e)) * np.cos(t), np.cos(np.radians(e)) * np.sin(t), np.sin(np.radians(e))]))
DIR.append(np.array([0.12, 0.1, 0.988]) / np.linalg.norm([0.12, 0.1, 0.988]))
STAR = [(A - 1.25 * d, A + 1.25 * d) for d in DIR]
S = 1.45
IN_H = [((-S, y0, 0.0), (S, y1, 0.0)) for y0, y1 in ((-1.0, 0.7), (0.3, 1.1), (1.0, -0.8), (-0.2, -0.5))]
IN_H += [((x0, -S, 0.0), (x1, S, 0.0)) for x0, x1 in ((-0.9, 0.2), (0.9, 0.5), (0.1, -1.0))]
IN_H = [(np.array(p), np.array(q)) for p, q in IN_H]
for fam in (STAR, IN_H):
    P = [pluecker(p, q) for p, q in fam]
    assert all(abs(meet(p, q)) < 1e-9 for p, q in combinations(P, 2))
    assert np.linalg.matrix_rank(np.array(P), tol=1e-9) == 3

ALT = ("Left, a bundle of ten lines in space through one point a, in all directions. Right, a flat patch of a plane h with "
       "seven lines in it, and any two of the lines meet.")


@figure("g7-grsm-planes", size=(FULL * 0.86, 1.95), panels=2, view=(-62, 24), alt=ALT)
def planes(cs):
    left, right = cs
    near = left.camera.eye * 5
    for p, q in STAR:
        left.segment3(p, q, color="accent", width=1.0)
    left.point(A + near, color="ink", r=2.2)
    left.label(A + near, "a", pos=8, gap=9, halo=True)
    right.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="accent", k=0.85, opacity=1.0, edge="muted")
    for p, q in IN_H:
        right.segment3(p + near, q + near, color="accent", width=1.0)
    right.label((S, S, 0), "h", pos="right")
