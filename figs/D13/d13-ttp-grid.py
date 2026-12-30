"""D13, Chapter 11, fig:ttp-grid. The coefficients of T(K4; x, y) in a grid: the box in column i and row j holds the
coefficient of x^i y^j. Computed below from the sum over all 64 subsets of the edges of K4, with the rank
r(A) = 4 - (number of components of the graph with the edge set A)."""

from itertools import combinations

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def rank(A):
    comp = {v: v for v in V}

    def find(v):
        while comp[v] != v:
            v = comp[v]
        return v
    r = 0
    for u, v in A:
        a, b = find(u), find(v)
        if a != b:
            comp[a] = b
            r += 1
    return r


def mul(p, q):
    out = {}
    for (a, b), s in p.items():
        for (c, d), t in q.items():
            out[(a + c, b + d)] = out.get((a + c, b + d), 0) + s * t
    return out


def power(p, n):
    out = {(0, 0): 1}
    for _ in range(n):
        out = mul(out, p)
    return out


XM1, YM1 = {(1, 0): 1, (0, 0): -1}, {(0, 1): 1, (0, 0): -1}
COEF = {}
for k in range(7):
    for A in combinations(E, k):
        term = mul(power(XM1, 3 - rank(A)), power(YM1, k - rank(A)))
        for key, s in term.items():
            COEF[key] = COEF.get(key, 0) + s
COEF = {key: s for key, s in COEF.items() if s}
assert COEF == {(3, 0): 1, (2, 0): 3, (1, 0): 2, (1, 1): 4, (0, 1): 2, (0, 2): 3, (0, 3): 1}
assert sum(COEF.values()) == 16

ALT = ("A grid of 4 by 4 boxes. The columns are numbered i = 0 to 3 from left to right and the rows j = 0 to 3 from "
       "bottom to top. Row 0 holds 2 at i = 1, 3 at i = 2 and 1 at i = 3; the box at i = 0 is empty. Row 1 holds 2 at i = 0 and 4 "
       "at i = 1. Row 2 holds 3 at i = 0, and row 3 holds 1 at i = 0. The other boxes are empty. The sum of the "
       "numbers is 16.")


@figure("d13-ttp-grid", size=(2.4, 2.4), aspect="equal", alt=ALT)
def grid(c):
    S = 0.5
    for i in range(4):
        for j in range(4):
            x, y = i * S, j * S
            v = COEF.get((i, j), 0)
            box = [(x, y), (x + S, y), (x + S, y + S), (x, y + S)]
            if v:
                c.region(box, color="accent", edge="muted", width=0.5)
            else:
                c.polygon(box, color="muted", width=0.5)
            if v:
                c.label((x + S / 2, y + S / 2), str(v), pos="center", size="small")
    for i in range(4):
        c.label((i * S + S / 2, 0), str(i), pos="below", size="scriptsize")
        c.label((0, i * S + S / 2), str(i), pos="left", size="scriptsize")
    c.label((4 * S + 0.05, 0), "i", pos="below right", size="scriptsize")
    c.label((0, 4 * S + 0.05), "j", pos="above left", size="scriptsize")
