"""D1, Chapter 14, fig:ramsey-recursion. The split at a vertex in the proof of lem:ram-split.

The vertex v on the left sends red (solid) edges to the set A above and blue (dashed) edges to the set B below. A
red triangle in A, standing for a red K_{s-1}, joins v to form a red K_s; a blue triangle in B, standing for a blue
K_{t-1}, joins v to form a blue K_t. The method: the points of B mirror those of A; the program checks that each
point lies inside its ellipse and that no edge from v crosses an edge of the triangle, so the three edges from v to
the triangle stay apart.
"""

import math

from mhb.figlib import FULL, figure, tint

RED, BLUE = "series5", "series1"
V = (0.0, 0.0)
CA, CB, RX, RY = (2.7, 1.0), (2.7, -1.0), 1.1, 0.68
PTS = [(2.6, 1.5), (2.1, 0.85), (3.0, 1.45), (3.3, 0.55)]   # the triangle 1, 2, 3 has its tip toward v
A = PTS
B = [(x, -y) for x, y in PTS]
TRI = [1, 2, 3]                                            # the clique inside each set


def inside(p, c):
    return ((p[0] - c[0]) / RX) ** 2 + ((p[1] - c[1]) / RY) ** 2 < 1


def crosses(p, q, r, t):
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return o(p, q, r) * o(p, q, t) < 0 and o(r, t, p) * o(r, t, q) < 0


assert all(inside(p, CA) for p in A) and all(inside(p, CB) for p in B)
assert not any(crosses(V, p, A[i], A[j]) for p in A for i in TRI for j in TRI if i < j)


def ellipse(c):
    return [(c[0] + RX * math.cos(t), c[1] + RY * math.sin(t)) for t in [2 * math.pi * k / 96 for k in range(96)]]


ALT = ("A point v on the left. Above right, an oval A with four points, each joined to v by a red solid edge; three "
       "of them form a thick red triangle, and their edges to v are thick. Below right, an oval B with four points, "
       "each joined to v by a blue dashed edge; three of them form a thick blue dashed triangle.")


@figure("d1-ramsey-recursion", size=(FULL * 0.75, 2.3), alt=ALT)
def recursion(c):
    for ctr, pts, col, dash, name, cl in ((CA, A, RED, "solid", "A", "K_{s-1}"),
                                          (CB, B, BLUE, "dashed", "B", "K_{t-1}")):
        c.path(ellipse(ctr), closed=True, color="muted", width=0.5, fill=tint(col, 0.9))
        for k, p in enumerate(pts):
            c.segment(V, p, color=col, dash=dash, width=1.3 if k in TRI else 0.5)
        for i in TRI:
            for j in TRI:
                if i < j:
                    c.segment(pts[i], pts[j], color=col, dash=dash, width=1.3)
        for p in pts:
            c.point(p, r=1.9)
        c.label((ctr[0] + RX, ctr[1]), name, pos="right", size="small")
        c.label(pts[2], cl, pos="above" if name == "A" else "below", size="scriptsize")
    c.point(V, r=2.4)
    c.label(V, "v", pos="left", size="small")
