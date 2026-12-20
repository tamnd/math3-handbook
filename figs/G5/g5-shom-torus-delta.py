"""G5, Chapter 6, fig:shom-torus-delta. The torus as a Delta complex with one vertex.

The unit square with a on the bottom and the top from left to right and b on both sides upwards. The diagonal c runs
from (0, 0) to (1, 1) and cuts the square into sigma = [(0,0), (1,0), (1,1)] and tau = [(0,0), (0,1), (1,1)]. Small
numbers 0, 1, 2 inside each triangle give the order of its vertices. The program checks that each face d_i of each
triangle, taken in the order of its vertices, is one of the arrows a, b, c with the same direction; it computes
d sigma = d tau = a + b - c, and it checks that the gluing makes the four corners one vertex.
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((0, 1), (1, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 0), (1, 1)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {r"\sigma": ((0, 0), (1, 0), (1, 1)), r"\tau": ((0, 0), (0, 1), (1, 1))}


def boundary(t):
    out = Counter()
    for i in range(3):
        face = t[:i] + t[i + 1:]
        assert face in ARROWS, (t, i)            # the face, in the order of t, is an arrow of the same direction
        out[ARROWS[face]] += (-1) ** i
    return {k: v for k, v in out.items() if v}


def corners():
    """Union-find on the corners: two arrows with one letter glue their tails and their heads."""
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
    return len({find(p) for p in parent})


assert boundary(TRIS[r"\sigma"]) == {"a": 1, "b": 1, "c": -1} == boundary(TRIS[r"\tau"])
assert corners() == 1

ALT = ("A square cut by the diagonal c from the lower left to the upper right corner. The bottom and the top carry "
       "arrows a pointing right, the two sides arrows b pointing up. The lower triangle is sigma and the upper "
       "triangle tau; small numbers zero, one, two in their corners give the order of the vertices. Each corner is v.")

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


@figure("g5-shom-torus-delta", size=(FULL * 0.45, 2.1), alt=ALT)
def plot(c):
    square(c, ARROWS, TRIS, {p: "v" for p in POS})
    c.view(-0.25, 1.25, -0.25, 1.25)
