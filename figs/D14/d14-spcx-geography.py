"""D14, Chapter 3, fig:spcx-geography. The graph of a quantified formula for generalized geography.

The program builds the graph from the formula, searches all games, and checks who wins, for this formula and for the one with
the quantifiers in another order. It also checks the numbers of vertices and edges.
"""

import math
from functools import lru_cache
from itertools import product

from mhb.figlib import FULL, figure, tint

CLAUSES = [(("x", 1), ("y", 1)), (("x", 0), ("y", 0))]   # (x or y) and (not x or not y)


def build(order, clauses):
    edges = []
    for i, v in enumerate(order):
        edges += [(("a", v), ("t", v)), (("a", v), ("f", v)), (("t", v), ("b", v)), (("f", v), ("b", v))]
        edges.append((("b", v), ("a", order[i + 1]) if i + 1 < len(order) else ("c",)))
    for j, clause in enumerate(clauses):
        edges.append((("c",), ("c", j)))
        for v, value in clause:
            edges += [(("c", j), ("l", j, v)), (("l", j, v), ("t" if value else "f", v))]
    return edges


def first_wins(edges, start):
    out = {}
    for u, v in edges:
        out.setdefault(u, []).append(v)

    @lru_cache(None)
    def wins(u, seen):
        return any(v not in seen and not wins(v, seen | {v}) for v in out[u])
    return wins(start, frozenset({start}))


def true(order, clauses, values=()):
    """The value of the formula in which the quantifiers are first 'exists', then 'for all', and so on."""
    if len(values) == len(order):
        val = dict(zip(order, values))
        return all(any(val[v] == w for v, w in k) for k in clauses)
    return (any, all)[len(values) % 2](true(order, clauses, (*values, b)) for b in (0, 1))


EDGES = build("zxy", CLAUSES)
VERTICES = {v for e in EDGES for v in e}
assert len(VERTICES) == 19 and len(set(EDGES)) == len(EDGES) == 25
assert true("zxy", CLAUSES) and first_wins(EDGES, ("a", "z"))
assert not true("yxz", CLAUSES) and not first_wins(build("yxz", CLAUSES), ("a", "y"))
LITS = list(product("xyz", (0, 1)))
for k1 in product(LITS, repeat=2):   # the two sides agree also for other formulas
    for k2 in product(LITS, repeat=2):
        if k1[0][0] != k1[1][0] and k2[0][0] != k2[1][0]:
            assert first_wins(build("zxy", [k1, k2]), ("a", "z")) == true("zxy", [k1, k2])

# Whose turn it is when the token comes to a vertex for the first time.
TURN = {("a", "z"): 0}
for u, v in EDGES:
    TURN.setdefault(v, 1 - TURN[u])
GAME = [("a", "z"), ("t", "z"), ("b", "z"), ("a", "x"), ("t", "x"), ("b", "x"), ("a", "y"), ("f", "y"), ("b", "y"),
        ("c",), ("c", 0), ("l", 0, "x")]
assert all(e in EDGES for e in zip(GAME, GAME[1:]))
assert [v for u, v in EDGES if u == GAME[-1]] == [("t", "x")] and ("t", "x") in GAME and TURN[GAME[-1]] == 1

AT = {("c",): (11.3, 0.0), ("c", 0): (12.5, 1.0), ("c", 1): (12.5, -1.0), ("l", 0, "x"): (13.7, 2.1),
      ("l", 0, "y"): (11.7, 2.1), ("l", 1, "x"): (13.7, -2.1), ("l", 1, "y"): (11.7, -2.1)}
for n, var in enumerate("zxy"):
    AT.update({("a", var): (3.7 * n, 0.0), ("t", var): (3.7 * n + 1.2, 0.85), ("f", var): (3.7 * n + 1.2, -0.85),
               ("b", var): (3.7 * n + 2.4, 0.0)})
assert set(AT) == VERTICES
NAME = {("c",): "c", ("l", 0, "x"): "x", ("l", 0, "y"): "y", ("l", 1, "x"): r"\neg x", ("l", 1, "y"): r"\neg y"}

ALT = ("A directed graph from left to right. Three diamonds in a row belong to z, x and y. Each has a vertex a at the left, "
       "t at the top, f at the bottom and b at the right. Then comes a vertex c with arrows to two clause vertices, one "
       "above and one below. The upper one has arrows to the literals x and y, the lower one to not x and not y. Curved arrows "
       "lead from x and y back to the vertices t of x and of y, and from not x and not y back to the vertices f. A dark "
       "way goes through t of z, t of x, f of y, c, the upper clause and the literal x.")


@figure("d14-spcx-geography", size=(FULL, 2.4), alt=ALT)
def geography(c):
    rad = 0.36
    dark = set(zip(GAME, GAME[1:]))
    for u, v in EDGES:
        p, q = AT[u], AT[v]
        on = (u, v) in dark
        if u[0] == "l":
            side = 1 if p[1] > 0 else -1
            m = ((p[0] + q[0]) / 2 + (0.6 if u[2] == "x" else 0.3), side * (4.6 if u[2] == "x" else 2.3))
        else:
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        pts = [tuple((1 - s)**2 * a + 2 * s * (1 - s) * b + s * s * d for a, b, d in zip(p, m, q))
               for s in (k / 120 for k in range(121))]
        pts = [r for r in pts if math.dist(r, p) > rad + 0.02 and math.dist(r, q) > rad + 0.06]
        c.path(pts if u[0] == "l" else [pts[0], pts[-1]], width=2.0 if on else 0.6, color="accent" if on else "ink",
               arrow="->")
    for v, p in AT.items():
        c.circle(p, rad, width=0.7, fill=tint("ink", 0.75) if TURN[v] else "white")
        c.label(p, NAME.get(v, v[0] if len(v) == 2 and v[0] != "c" else ""), pos="center", size="scriptsize")
    for n, var in enumerate("zxy"):
        c.label((3.7 * n + 1.2, 0), (r"\exists ", r"\forall ")[n % 2] + var, pos="center", size="footnotesize")
    c.label((12.95, 0.95), r"x \vee y", pos="right", size="footnotesize")
    c.label((12.95, -0.95), r"\neg x \vee \neg y", pos="right", size="footnotesize")
