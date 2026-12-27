"""A15, Chapter 5, fig:fusn-gl3. The Fano plane with a point and a line through it, and the two stabilizers of order 24 in GL_3(2)."""

from itertools import combinations, product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

VEC = [v for v in product((0, 1), repeat=3) if any(v)]


def add(u, v):
    return tuple((a + b) % 2 for a, b in zip(u, v))


GROUP = [(a, b, c) for a in VEC for b in VEC for c in VEC if b != a and c not in (a, b, add(a, b))]  # images of e_1, e_2, e_3
assert len(GROUP) == 168


def act(g, v):
    w = (0, 0, 0)
    for x, col in zip(v, g):
        if x:
            w = add(w, col)
    return w


E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
LINE = {E1, E2, add(E1, E2)}
N1 = {g for g in GROUP if act(g, E1) == E1}
N2 = {g for g in GROUP if {act(g, v) for v in LINE} == LINE}
assert (len(N1), len(N2), len(N1 & N2)) == (24, 24, 8)
LINES = [set(t) for t in combinations(VEC, 3) if add(t[0], t[1]) == t[2]]
assert len(LINES) == 7 and LINE in LINES
ALT = ("Left: the Fano plane, a triangle with the vertices e1 at the lower left, e2 at the lower right and e3 on top, the middle points of the sides, the center, three "
       "lines through the center and a circle. The point e1 and the lower side with e1, e1 + e2, e2 are marked. Right: a diagram of subgroups, "
       "GL3(2) with the order 168 on top, the stabilizers N_G(V1) and N_G(V2) with the order 24 below it, and P with the order 8 at the bottom.")


@figure("a15-fusn-gl3", size=(FULL, 2.6), alt=ALT)
def gl3(c):
    pos = {E3: (0, 2.0)}
    pos[E1], pos[E2] = [(2.0 * cos(t), 2.0 * sin(t)) for t in (7 * pi / 6, 11 * pi / 6)]
    for u, v in combinations((E1, E2, E3), 2):
        pos[add(u, v)] = tuple((a + b) / 2 for a, b in zip(pos[u], pos[v]))
    pos[(1, 1, 1)] = (0, 0)
    for L in LINES:
        pts = sorted((pos[v] for v in L))
        if L == {add(E1, E2), add(E1, E3), add(E2, E3)}:
            assert all(abs(p[0] ** 2 + p[1] ** 2 - 1) < 1e-9 for p in pts)
            c.circle((0, 0), 1.0, color="muted", width=0.9)
        else:
            far = max(combinations(pts, 2), key=lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2)
            c.segment(*far, color="accent" if L == LINE else "muted", width=2.4 if L == LINE else 0.9)
    for v, p in pos.items():
        c.point(p, r=4.0 if v == E1 else 2.4, color="accent" if v == E1 else "ink")
    c.label(pos[E1], "e_1", pos="below left", color="accent", size="small")
    c.label(pos[E2], "e_2", pos="below right", size="small")
    c.label(pos[E3], "e_3", pos="above", size="small")
    c.label(pos[add(E1, E2)], "e_1 + e_2", pos="below", size="small", gap=4.0)
    g, a, b, p = (7.2, 1.9), (5.5, 0.4), (8.9, 0.4), (7.2, -1.1)
    for u, v in ((g, a), (g, b), (a, p), (b, p)):
        c.segment((u[0] + 0.24 * (v[0] - u[0]), u[1] + 0.24 * (v[1] - u[1])), (u[0] + 0.76 * (v[0] - u[0]), u[1] + 0.76 * (v[1] - u[1])), color="muted", width=0.9)
    c.label((g[0], g[1] + 0.05), r"\mathrm{GL}_3(2)", pos="center", size="small")
    c.label((g[0] + 0.62, g[1] + 0.05), "168", pos="right", size="small", color="muted")
    c.label(a, "N_G(V_1)", pos="center", size="small")
    c.label((a[0] - 0.55, a[1]), "24", pos="left", size="small", color="muted")
    c.label(b, "N_G(V_2)", pos="center", size="small")
    c.label((b[0] + 0.55, b[1]), "24", pos="right", size="small", color="muted")
    c.label(p, "P", pos="center", size="small")
    c.label((p[0] + 0.12, p[1]), "8", pos="right", size="small", color="muted")
