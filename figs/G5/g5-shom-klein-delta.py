"""G5, Chapter 6, fig:shom-klein-delta. The Klein bottle as a Delta complex with one vertex.

The unit square with (s, 0) glued to (s, 1) and (0, t) glued to (1, 1 - t). The edge a runs from left to right on the
bottom and the top; the edge b runs up the left side and down the right side; the diagonal c runs from (0, 0) to
(1, 1). The triangles are sigma = [(0,0), (1,1), (1,0)] and tau = [(0,0), (0,1), (1,1)], with small numbers for the
order of their vertices. The program checks that each face of each triangle is an arrow of the same direction,
computes d sigma = b - a + c and d tau = a - c + b, checks that the corners form one vertex, and that the boundaries
span e_1 = a + b - c and 2 b in the basis e_1, b, c, which gives H_1 = Z + Z/2.
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((0, 1), (1, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 1), (1, 0)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {r"\sigma": ((0, 0), (1, 1), (1, 0)), r"\tau": ((0, 0), (0, 1), (1, 1))}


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
assert boundary(TRIS[r"\tau"]) == {"a": 1, "c": -1, "b": 1}
assert len(set(classes().values())) == 1
# coordinates in the basis e_1 = a + b - c, b, c of Z^3, where a = e_1 - b + c
vec = {"a": np.array([1, -1, 1]), "b": np.array([0, 1, 0]), "c": np.array([0, 0, 1])}
ds = vec["b"] - vec["a"] + vec["c"]
dt = vec["a"] - vec["c"] + vec["b"]
assert list(dt) == [1, 0, 0] and list(ds) == [-1, 2, 0]

ALT = ("A square cut by the diagonal c from the lower left to the upper right corner. The bottom and the top carry "
       "a pointing right; the left side carries b pointing up and the right side b pointing down. All four corners "
       "are v. The triangles are sigma below the diagonal and tau above it, with small numbers for the order of "
       "their vertices.")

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


@figure("g5-shom-klein-delta", size=(FULL * 0.45, 2.1), alt=ALT)
def plot(c):
    square(c, ARROWS, TRIS, {p: "v" for p in POS})
    c.view(-0.25, 1.25, -0.25, 1.25)
