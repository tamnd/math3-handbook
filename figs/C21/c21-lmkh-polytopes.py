"""C21, Chapter 4, fig:lmkh-polytopes. The best-response polytopes P and Q of the game eq:lmkh-example.

P is the set of x >= 0 in R^3 with B^T x <= 1, and Q the set of y >= 0 in R^2 with A y <= 1. A point has the label i
(a row) if x_i = 0 or (A y)_i = 1, and the label 3 + j (a column) if (B^T x)_j = 1 or y_j = 0. The program finds
the vertices of P and Q from all choices of m (or n) tight inequalities in exact arithmetic, checks them and their
labels against the table of the text, checks that the game is nondegenerate (each vertex has exactly m or n labels),
and finds the three completely labeled pairs other than (0, 0). The edges join the vertices that share all labels
but one. P is drawn in an oblique view from the side where all coordinates are large: the facets with the labels 4
and 5 face the reader, and the three edges at the origin, which lie only on the coordinate planes, are hidden.
"""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure

A = [[6, 1], [4, 2], [1, 3]]
B = [[5, 4], [4, 5], [3, 1]]
M, N = 3, 2


def solve(rows, rhs):
    """The solution of the square system rows z = rhs, or None if the system is singular."""
    n = len(rows)
    a = [[F(x) for x in r] + [F(b)] for r, b in zip(rows, rhs)]
    for c in range(n):
        piv = next((r for r in range(c, n) if a[r][c] != 0), None)
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return tuple(a[r][n] / a[r][r] for r in range(n))


def cons_p():
    """The inequalities of P as label: (normal, bound), each normal . x <= bound."""
    out = {i + 1: ([-1 if k == i else 0 for k in range(M)], 0) for i in range(M)}
    out.update({M + 1 + j: ([B[i][j] for i in range(M)], 1) for j in range(N)})
    return out


def cons_q():
    out = {M + 1 + j: ([-1 if k == j else 0 for k in range(N)], 0) for j in range(N)}
    out.update({i + 1: ([A[i][j] for j in range(N)], 1) for i in range(M)})
    return out


def dot(a, z):
    return sum(x * y for x, y in zip(a, z))


def vertices(cons, dim):
    """Each vertex with its set of labels."""
    out = {}
    for S in combinations(sorted(cons), dim):
        z = solve([cons[l][0] for l in S], [cons[l][1] for l in S])
        if z is not None and all(dot(a, z) <= b for a, b in cons.values()):
            out[z] = frozenset(l for l, (a, b) in cons.items() if dot(a, z) == b)
    return out


def edges(verts, dim):
    return [(u, v) for u, v in combinations(verts, 2) if len(verts[u] & verts[v]) == dim - 1]


PV, QV = vertices(cons_p(), M), vertices(cons_q(), N)
T = F(1, 3)
assert PV == {(0, 0, 0): {1, 2, 3}, (0, 0, T): {1, 2, 4}, (0, F(2, 11), F(1, 11)): {1, 4, 5},
              (0, F(1, 5), 0): {1, 3, 5}, (F(1, 9), F(1, 9), 0): {3, 4, 5}, (F(1, 5), 0, 0): {2, 3, 4}}
assert QV == {(0, 0): {4, 5}, (0, T): {3, 4}, (F(1, 10), F(3, 10)): {2, 3}, (F(1, 8), F(1, 4)): {1, 2},
              (F(1, 6), 0): {1, 5}}
assert all(len(s) == M for s in PV.values()) and all(len(s) == N for s in QV.values())
EQ = [(u, v) for u in PV for v in QV if PV[u] | QV[v] == set(range(1, M + N + 1)) and (any(u) or any(v))]
EQ.sort(key=lambda e: -e[0][0])                 # E_1, E_2, E_3 in the order of the text
assert EQ == [((F(1, 5), 0, 0), (F(1, 6), 0)), ((F(1, 9), F(1, 9), 0), (F(1, 8), F(1, 4))),
              ((0, F(2, 11), F(1, 11)), (F(1, 10), F(3, 10)))]
PE, QE = edges(PV, M), edges(QV, N)
assert len(PE) == 9 and len(QE) == 5
HIDDEN = [e for e in PE if (0, 0, 0) in e]      # the edges on the coordinate planes only
S = 12.0


def proj(x):
    """The oblique view of P: x_1 toward the lower left, x_2 to the right, x_3 up."""
    return (S * (float(x[1]) - 0.75 * float(x[0])), S * (float(x[2]) - 0.5 * float(x[0])))


def qpt(y):
    return (S * float(y[0]), S * float(y[1]))


def names(s):
    return ",".join(str(l) for l in sorted(s))


PPOS = {(0, 0, 0): "below right", (0, 0, T): "right", (0, F(2, 11), F(1, 11)): "right",
        (0, F(1, 5), 0): "below right", (F(1, 9), F(1, 9), 0): "below left", (F(1, 5), 0, 0): "left"}
SIDE = {1: "right", 2: "right", 3: "above", 4: "left", 5: "below"}

ALT = ("Two drawings side by side. Left: a solid in space with six corners, cut from the corner of the positive "
       "coordinates by two slanted planes; three edges at the origin are dashed, and each corner carries its three "
       "labels, as 1, 2, 3 at the origin and 2, 3, 4 on the x_1 axis. Right: a pentagon in the plane with corners "
       "(0, 0), (0, 1/3), (1/10, 3/10), (1/8, 1/4) and (1/6, 0); each side carries one label, 4 on the y_2 axis, "
       "5 on the y_1 axis and 3, 2 and 1 on the three slanted sides. The corners of the three equilibria are "
       "marked E_1, E_2 and E_3 in both drawings.")


@figure("c21-lmkh-polytopes", size=(FULL, 2.5), panels=2, alt=ALT)
def polytopes(p, q):
    p.view(-3.4, 3.6, -2.3, 5.1)
    p.caption = "$P$"
    o = proj((0, 0, 0))
    for end, name in (((F(3, 10), 0, 0), "x_1"), ((0, F(3, 10), 0), "x_2"), ((0, 0, F(43, 100)), "x_3")):
        p.arrow(o, proj(end), color="muted", width=0.4, label=name)
    for u, v in PE:
        p.segment(proj(u), proj(v), color="ink", width=0.9, dash="dashed" if (u, v) in HIDDEN else "solid")
    for u, s in PV.items():
        p.point(proj(u), r=1.4)
        p.label(proj(u), names(s), pos=PPOS[u], gap=5.0 if PPOS[u] == "below left" else 2.0, size="footnotesize")
    q.view(-1.0, 3.2, -0.9, 5.1)
    q.caption = "$Q$"
    o = qpt((0, 0))
    q.arrow(o, qpt((F(23, 100), 0)), color="muted", width=0.4, label="y_1")
    q.arrow(o, qpt((0, F(42, 100))), color="muted", width=0.4, label="y_2")
    ring = [(0, 0), (0, T), (F(1, 10), F(3, 10)), (F(1, 8), F(1, 4)), (F(1, 6), 0)]
    q.polygon([qpt(y) for y in ring], color="ink", width=0.9)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        (lab,) = QV[a] & QV[b]
        mid = ((qpt(a)[0] + qpt(b)[0]) / 2, (qpt(a)[1] + qpt(b)[1]) / 2)
        q.label(mid, str(lab), pos=SIDE[lab], gap=2.0, color="muted", size="footnotesize")
    for v in QV:
        q.point(qpt(v), r=1.4)
    for k, (u, v) in enumerate(EQ, 1):
        p.point(proj(u), r=2.0, color="accent")
        q.point(qpt(v), r=2.0, color="accent")
        p.label(proj(u), f"E_{k}", pos={1: "below right", 2: "below right", 3: "above"}[k], color="accent",
                gap=3.5, size="footnotesize")
        q.label(qpt(v), f"E_{k}", pos={1: "above right", 2: "left", 3: "above right"}[k], color="accent",
                gap=3.0, size="footnotesize")
