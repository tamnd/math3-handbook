"""C21, Chapter 4, fig:lmkh-path. The Lemke-Howson path with the dropped label 2 for the game eq:lmkh-example.

P is the set of x >= 0 in R^3 with B^T x <= 1, and Q the set of y >= 0 in R^2 with A y <= 1. A point has the label i
(a row) if x_i = 0 or (A y)_i = 1, and the label 3 + j (a column) if (B^T x)_j = 1 or y_j = 0. The program finds
the vertices of P and Q from all choices of m (or n) tight inequalities in exact arithmetic, checks them and their
labels against the table of the text, checks that the game is nondegenerate (each vertex has exactly m or n labels),
and finds the three completely labeled pairs other than (0, 0). Then it runs the Lemke-Howson algorithm from (0, 0)
for each dropped label, checks the path for the label 2 step by step against the text of sec:lmkh-algorithm, and
checks that it ends at E_3. The edges join the vertices that share all labels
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


PPOS = {(0, 0, 0): "above left", (0, 0, T): "right", (0, F(2, 11), F(1, 11)): "right",
        (0, F(1, 5), 0): "below right", (F(1, 9), F(1, 9), 0): "below left", (F(1, 5), 0, 0): "left"}
SIDE = {1: "right", 2: "right", 3: "above", 4: "left", 5: "below"}



def other_end(verts, dim, u, drop):
    """The vertex at the other end of the edge that drops the label `drop` at the vertex u."""
    (w,) = [w for w in verts if w != u and verts[u] - {drop} <= verts[w]]
    return w


def lemke_howson(k):
    """The steps (side, from, to, dropped, picked up) of the path from (0, 0) with the dropped label k."""
    u, v = (0,) * M, (0,) * N
    side, drop, steps = ("P" if k <= M else "Q"), k, []
    while True:
        if side == "P":
            w = other_end(PV, M, u, drop)
            (new,) = PV[w] - PV[u]
            steps.append(("P", u, w, drop, new))
            u = w
        else:
            w = other_end(QV, N, v, drop)
            (new,) = QV[w] - QV[v]
            steps.append(("Q", v, w, drop, new))
            v = w
        if new == k:
            return steps, (u, v)
        side, drop = ("Q" if side == "P" else "P"), new


PATHS = {k: lemke_howson(k) for k in range(1, M + N + 1)}
assert all(end in EQ for _, end in PATHS.values())
STEPS, END = PATHS[2]
C, Bv, Q3 = (0, F(1, 5), 0), (0, F(2, 11), F(1, 11)), (0, T)
assert STEPS == [("P", (0, 0, 0), C, 2, 5), ("Q", (0, 0), Q3, 5, 3), ("P", C, Bv, 3, 4),
                 ("Q", Q3, (F(1, 10), F(3, 10)), 4, 2)]
assert END == EQ[2]
MARK = {1: "below right", 2: "left", 3: "right", 4: "above"}
PPOS[C] = "right"                   # room below the corner 1, 3, 5 for the label of step 1

ALT = ("The two drawings of the polytopes P and Q of the previous figure, in gray, with a path of four accent "
       "arrows. Step 1 goes in P from the origin along the x_2 axis to the corner 1, 3, 5, and is marked 1: -2, +5. "
       "Step 2 goes in Q from the origin up the y_2 axis to the corner (0, 1/3), marked 2: -5, +3. Step 3 goes in P "
       "up to the corner 1, 4, 5, marked 3: -3, +4. Step 4 goes in Q along the top side to the corner (1/10, 3/10), "
       "marked 4: -4, +2. The last corners in P and Q are marked E_3.")


@figure("c21-lmkh-path", size=(FULL, 2.5), panels=2, alt=ALT)
def path(p, q):
    p.view(-3.4, 3.6, -2.3, 5.1)
    p.caption = "$P$"
    for u, v in PE:
        p.segment(proj(u), proj(v), color="muted", width=0.6, dash="dashed" if (u, v) in HIDDEN else "solid")
    for u, s in PV.items():
        p.point(proj(u), r=1.2, color="muted")
        p.label(proj(u), names(s), pos=PPOS[u], gap=8.0 if PPOS[u] == "below left" else 2.0, color="muted",
                size="footnotesize")
    q.view(-1.0, 3.2, -0.9, 5.1)
    q.caption = "$Q$"
    ring = [(0, 0), (0, T), (F(1, 10), F(3, 10)), (F(1, 8), F(1, 4)), (F(1, 6), 0)]
    q.polygon([qpt(y) for y in ring], color="muted", width=0.6)
    for v in QV:
        q.point(qpt(v), r=1.2, color="muted")
    for t, (side, a, b, drop, new) in enumerate(STEPS, 1):
        c, f = (p, proj) if side == "P" else (q, qpt)
        c.arrow(f(a), f(b), color="accent", width=1.2)
        mid = ((f(a)[0] + f(b)[0]) / 2, (f(a)[1] + f(b)[1]) / 2)
        if t == 1:                        # edges of P cross the middle of step 1, so label its end
            mid = f(b)
        c.label(mid, rf"{t}{{:}}\; {{-}}{drop}, {{+}}{new}", pos=MARK[t], color="accent", gap={1: 4.0, 4: 4.5}.get(t, 2.5),
                size="footnotesize")
    p.point(proj(END[0]), r=2.0, color="accent", label="E_3", pos="above", gap=3.5, size="footnotesize")
    q.point(qpt(END[1]), r=2.0, color="accent", label="E_3", pos="right", gap=3.0, size="footnotesize")
