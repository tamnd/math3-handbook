"""C17, Chapter 7, fig:lpcx-d-step. The wedge over an edge of a pentagon, cut by a plane through the point u~.

The pentagon P has the vertices u = (0, 0), (1.3, 0.9), (0.8, 2), (-0.8, 2), (-1.3, 0.9); its top edge f lies on
x_2 = 2, so s(x) = 2 - x_2. The wedge over f is {(x, t) : x in P, |t| <= s(x)}. The program lists its vertices and
checks that they are the points (x, +-s(x)) for the vertices x of P, with one point over each end of f (part (3)
of lem:lpcx-wedge): 8 vertices. The plane 0.3 x_1 - 0.3 x_2 + t = 0 passes through u~ = (u, 0), and W is the part
with 0.3 x_1 - 0.3 x_2 + t <= 0. The program checks that u~ is a vertex of W, that no vertex of the wedge lies on the
plane, and that each of the 7 rows of W gives a facet, as in part (A) of the proof of lem:lpcx-step.
"""

import numpy as np

from _lpcx import find, polytope
from mhb.figlib import figure

PENT = [(0.0, 0.0), (1.3, 0.9), (0.8, 2.0), (-0.8, 2.0), (-1.3, 0.9)]


def rows_of(poly):
    """The rows a x <= b of the convex polygon with the corners in counterclockwise order."""
    out = []
    for i in range(len(poly)):
        p, q = np.array(poly[i]), np.array(poly[(i + 1) % len(poly)])
        a = np.array([q[1] - p[1], p[0] - q[0]])
        out.append((a, a @ p))
    return out


ROWS = rows_of(PENT)
F = 2                                    # the edge from (0.8, 2) to (-0.8, 2)
AF, BF = ROWS[F]
AF, BF = AF / AF[1], BF / AF[1]          # the row x_2 <= 2, so that s(x) = 2 - x_2
assert np.allclose(AF, [0, 1]) and np.isclose(BF, 2)
AW = [np.append(a, 0.0) for i, (a, b) in enumerate(ROWS) if i != F] + [np.append(AF, 1.0), np.append(AF, -1.0)]
BW = [b for i, (a, b) in enumerate(ROWS) if i != F] + [BF, BF]
WEDGE, _, WEDGE_EDGES, _ = polytope(AW, BW)


def s(x):
    return 2.0 - x[1]


expected = [(x[0], x[1], t) for x in PENT for t in sorted({s(x), -s(x)})]
assert len(WEDGE) == 8 and all(any(np.allclose(w, e) for w in WEDGE) for e in expected)
CUT = np.array([0.3, -0.3, 1.0])
assert all(abs(CUT @ w) > 1e-6 for w in WEDGE)
CELL, CELL_TIGHT, CELL_EDGES, CELL_FACETS = polytope(AW + [CUT], BW + [0.0])
UT = find(CELL, (0, 0, 0))
CUT_ROW = len(AW)
assert CUT_ROW in CELL_FACETS and CUT_ROW in CELL_TIGHT[UT]
assert len(CELL_FACETS) == len(AW) + 1

ALT = ("A solid in space over a pentagon in the horizontal plane. Over each point of the pentagon it has a vertical "
       "segment that is longest over the bottom corner u and shrinks to a point over the top edge f, so the solid "
       "is a wedge with a sharp ridge along f. A tilted plane through the midpoint u~ of the segment over u cuts the "
       "wedge; the part below the plane, W, is shaded, and the edges of the part above it are dashed.")


@figure("c17-lpcx-d-step", size=(3.2, 2.7), view=(-70, 18), target=(0.0, 1.0, 0.0), alt=ALT)
def d_step(a):
    for r, idx in CELL_FACETS.items():
        pts = [CELL[i] for i in idx]
        if r == CUT_ROW:
            a.polygon3(pts, fill="accent", k=0.75, opacity=0.55, edge=None)
        else:
            a.polygon3(pts, fill="accent", k=0.88, opacity=0.6, edge=None)
    for i, j in CELL_EDGES:
        on_cut = CUT_ROW in CELL_TIGHT[i] and CUT_ROW in CELL_TIGHT[j]
        on_f = {len(AW) - 2, len(AW) - 1} <= CELL_TIGHT[i] & CELL_TIGHT[j]
        a.segment3(CELL[i], CELL[j], color="accent" if on_cut else "ink", width=1.1 if on_cut or on_f else 0.6)
    for i, j in WEDGE_EDGES:
        p, q = WEDGE[i], WEDGE[j]
        fp, fq = CUT @ p, CUT @ q
        if fp < 0 and fq < 0:
            continue
        if fp < 0:
            p = p + fp / (fp - fq) * (q - p)
        elif fq < 0:
            q = q + fq / (fq - fp) * (p - q)
        a.segment3(p, q, color="muted", width=0.5, dash="dashed")
    a.point((0, 0, 0), color="accent")
    a.label((0, 0, 0), r"\tilde u", pos="left", gap=4, color="accent")
    a.point((0, 0, -2))
    a.label((0, 0, -2), "(u, -s(u))", pos="below", gap=4)
    a.point((0, 0, 2), r=1.3, hollow=True)
    a.label((0, 0, 2), "(u, s(u))", pos="above", gap=4)
    a.label((-0.1, 2.0, 0.0), "f", pos="below", gap=3)
    a.label((0.0, 0.9, -0.9), "W", pos="center")
