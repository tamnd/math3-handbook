"""G5, Chapter 6, fig:shom-rp2-delta. The projective plane as a Delta complex with two vertices.

The unit square with each boundary point p glued to (1, 1) - p. The edge a runs from (0, 0) to (1, 0) and from (1, 1)
to (0, 1); the edge b runs from (0, 0) to (0, 1) and from (1, 1) to (1, 0); the diagonal c runs from (0, 0) to (1, 1).
The triangles are sigma = [(0,0), (1,1), (1,0)] and tau = [(0,0), (1,1), (0,1)], with small numbers for the order of
their vertices. The program checks that each face of each triangle is an arrow of the same direction, computes
d sigma = b - a + c and d tau = a - b + c, checks that the corners form two vertices, and that the Smith form of the
boundary matrix on the cycles a - b, c is diag(1, 2).
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((1, 1), (0, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 1), (1, 0)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {r"\sigma": ((0, 0), (1, 1), (1, 0)), r"\tau": ((0, 0), (1, 1), (0, 1))}


def boundary(t):
    out = Counter()
    for i in range(3):
        face = t[:i] + t[i + 1:]
        assert face in ARROWS, (t, i)
        out[ARROWS[face]] += (-1) ** i
    return {k: v for k, v in out.items() if v}


def classes():
    parent = {p: p for p in ((0, 0), (1, 0), (0, 1), (1, 1))}

    def find(p):
        while parent[p] != p:
            p = parent[p]
        return p

    first = {}
    for (p, q), x in ARROWS.items():
        if x in first:
            p0, q0 = first[x]
            parent[find(p)] = find(p0)
            parent[find(q)] = find(q0)
        else:
            first[x] = (p, q)
    return {p: find(p) for p in parent}


assert boundary(TRIS[r"\sigma"]) == {"b": 1, "a": -1, "c": 1}
assert boundary(TRIS[r"\tau"]) == {"a": 1, "b": -1, "c": 1}
cl = classes()
assert cl[(0, 0)] == cl[(1, 1)] != cl[(1, 0)] == cl[(0, 1)]
M = np.array([[-1, 1], [1, 1]])                 # the columns d sigma, d tau in the basis a - b, c
assert abs(round(np.linalg.det(M))) == 2 and np.gcd.reduce(M.flatten()) == 1

ALT = ("A square cut by the diagonal c from the lower left to the upper right corner. The bottom carries a pointing "
       "right and the top a pointing left; the left side carries b pointing up and the right side b pointing down. "
       "The lower left and upper right corners are v, the other two are w. The triangles are sigma below the "
       "diagonal and tau above it, with small numbers for the order of their vertices.")

POS = {(0, 0): "below left", (1, 0): "below right", (1, 1): "above right", (0, 1): "above left"}


def square(c, arrows, tris, verts):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.85)
    for (p, q), x in arrows.items():
        p, q = np.array(p, float), np.array(q, float)
        c.segment(p, q, width=0.8)
        c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), width=0.9)
        m = (p + q) / 2
        if x == "c":
            c.label(m + np.array([0.04, -0.04]), x, pos="below right", size="footnotesize")
        else:
            out = m - np.array([0.5, 0.5])
            c.label(m, x, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    for name, t in tris.items():
        P = [np.array(v, float) for v in t]
        ctr = sum(P) / 3
        c.label(ctr, name, pos="center", size="footnotesize")
        for k, v in enumerate(P):
            c.label(v + 0.24 * (ctr - v) / np.linalg.norm(ctr - v), str(k), pos="center", size="tiny")
    for p, name in verts.items():
        c.point(p, name, pos=POS[p], r=1.8, size="footnotesize")


@figure("g5-shom-rp2-delta", size=(FULL * 0.45, 2.1), alt=ALT)
def plot(c):
    square(c, ARROWS, TRIS, {(0, 0): "v", (1, 1): "v", (1, 0): "w", (0, 1): "w"})
    c.view(-0.25, 1.25, -0.25, 1.25)
