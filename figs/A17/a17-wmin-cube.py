"""A17, Chapter 2, fig:wmin-cube. The signed cube A_3.

A_1 = [[0, 1], [1, 0]] and A_n = [[A_{n-1}, I], [I, -A_{n-1}]]. The vertex x = x_1x_2x_3 has the number
x_1 + 2x_2 + 4x_3, and the edge between two neighbours carries the entry of A_3 at their numbers: a solid edge for +1
and a dashed edge for -1. The method: the program builds A_3, checks that its absolute values form the adjacency
matrix of the cube, that A_3^2 = 3I, and that around each of the six faces the product of the four signs is -1.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, style


def signed(n):
    A = np.array([[0.0, 1.0], [1.0, 0.0]])
    for _ in range(n - 1):
        m = len(A)
        A = np.block([[A, np.eye(m)], [np.eye(m), -A]])
    return A


N = 3
A3 = signed(N)
V = list(itertools.product((0, 1), repeat=N))


def num(x):
    return sum(x[k] << k for k in range(N))


for x in V:
    for y in V:
        d = sum(a != b for a, b in zip(x, y))
        assert abs(A3[num(x), num(y)]) == (1 if d == 1 else 0)
assert np.allclose(A3 @ A3, N * np.eye(2 ** N))
EDGES = [(x, y) for x in V for y in V if num(x) < num(y) and sum(a != b for a, b in zip(x, y)) == 1]
assert len(EDGES) == 12
for k in range(N):
    for c in (0, 1):
        face = [x for x in V if x[k] == c]
        sign = np.prod([A3[num(x), num(y)] for x, y in EDGES if x in face and y in face])
        assert sign == -1
NEG = sum(A3[num(x), num(y)] < 0 for x, y in EDGES)

ALT = (f"A cube in space. Each corner carries a label of three binary digits x1 x2 x3. Of the twelve edges, {NEG} "
       "are dashed, for the sign -1, and the others are solid, for the sign +1. Each of the six square faces has one "
       "or three dashed edges.")

CENTER = np.full(N, 0.5)
SPECIAL = {(0, 1, 0): 150.0, (1, 0, 1): -40.0}   # two corners whose label would touch an edge


@figure("a17-wmin-cube", size=(FULL, 2.8), view=(-58, 20), alt=ALT)
def cube(cv):
    for x, y in EDGES:
        neg = A3[num(x), num(y)] < 0
        cv.segment3(np.array(x, float), np.array(y, float), color="accent" if neg else "ink",
                    width=style.VECTOR, dash="dashed" if neg else "solid")
    for x in V:
        p = np.array(x, float)
        cv.point(p, color="ink", r=1.8)
        out = cv.P(p) - cv.P(CENTER)
        ang = SPECIAL.get(x, float(np.degrees(np.arctan2(out[1], out[0]))))
        cv.label(p, "".join(map(str, x)), pos=ang, size="footnotesize", gap=4)
