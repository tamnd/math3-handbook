"""G26, Chapter 3, fig:pltp-moving. A pyramid over a square, and the same rows after one facet number moves.

The rows are z >= 0, x + z <= h, -x + z <= 1, y + z <= 1 and -y + z <= 1. For h = 1 this is a pyramid with the apex
(0, 0, 1): 5 vertices, 8 edges and 5 facets, and the apex lies in four facets. For h = 3/5 the apex splits into the
edge from (-1/5, -1/5, 4/5) to (-1/5, 1/5, 4/5), and the polytope has 6 vertices, 9 edges and 5 facets, with three
facets at each vertex. The program finds the vertices and edges in exact arithmetic and checks these counts. It
draws an edge dashed when both of its facets face away from the viewer.
"""

from fractions import Fraction as Fr
from itertools import combinations

from mhb.figlib import FULL, figure


def rows(h):
    return [((0, 0, -1), 0), ((1, 0, 1), h), ((-1, 0, 1), 1), ((0, 1, 1), 1), ((0, -1, 1), 1)]


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def solve(sel):
    (a, p), (b, q), (c, r) = sel
    d = det3(a, b, c)
    if d == 0:
        return None
    def rep(k):
        m = [list(a), list(b), list(c)]
        for i, val in enumerate((p, q, r)):
            m[i][k] = val
        return det3(*m)
    return tuple(Fr(rep(k)) / d for k in range(3))


def polytope(h):
    R = rows(h)
    verts = {}
    for sel in combinations(range(5), 3):
        x = solve([R[i] for i in sel])
        if x is None or any(sum(a[k] * x[k] for k in range(3)) > b for a, b in R):
            continue
        verts[x] = frozenset(i for i, (a, b) in enumerate(R) if sum(a[k] * x[k] for k in range(3)) == b)
    edges = [(p, q) for p, q in combinations(verts, 2) if len(verts[p] & verts[q]) >= 2]
    return R, verts, edges


R1, V1, E1 = polytope(Fr(1))
assert len(V1) == 5 and len(E1) == 8 and max(len(s) for s in V1.values()) == 4
R2, V2, E2 = polytope(Fr(3, 5))
assert len(V2) == 6 and len(E2) == 9 and all(len(s) == 3 for s in V2.values())
assert (Fr(-1, 5), Fr(-1, 5), Fr(4, 5)) in V2 and (Fr(-1, 5), Fr(1, 5), Fr(4, 5)) in V2

TOWARD = (0.4, -1.0, 0.3)  # the direction from the polytope to the viewer


def screen(p):
    x, y, z = (float(c) for c in p)
    return (x + 0.4 * y, z + 0.3 * y)


def draw(ax, R, verts, edges, marked):
    front = [sum(a[k] * TOWARD[k] for k in range(3)) > 0 for a, b in R]
    for p, q in edges:
        shared = verts[p] & verts[q]
        hidden = not any(front[i] for i in shared)
        ax.segment(screen(p), screen(q), color="ink", width=0.6, dash="dashed" if hidden else "solid")
    for p in verts:
        ax.point(screen(p), r=1.0)
    for p in marked:
        ax.point(screen(p), r=1.8)


ALT = ("Two panels. Left: a pyramid over a square base, drawn in perspective, with the apex at the top. Right: the "
       "same picture after the right front face moves inward; the apex is replaced by a short edge, drawn thick, "
       "that runs from front to back, and the solid now has two triangles and three quadrilaterals as faces.")


@figure("g26-pltp-moving", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def moving(left, right):
    left.view(-1.6, 1.8, -0.8, 1.5)
    draw(left, R1, V1, E1, [(0, 0, 1)])
    left.label(screen((0, 0, 1)), "(0,0,1)", pos="above")
    left.label((0.1, -0.65), "h = 1", pos="center")
    right.view(-1.6, 1.8, -0.8, 1.5)
    top = [(Fr(-1, 5), Fr(-1, 5), Fr(4, 5)), (Fr(-1, 5), Fr(1, 5), Fr(4, 5))]
    draw(right, R2, V2, E2, top)
    right.segment(screen(top[0]), screen(top[1]), color="ink", width=1.6)
    right.label((0.1, -0.65), "h = 3/5", pos="center")
