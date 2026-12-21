"""A8, Chapter 4, fig:ctab-d4-q8. The symmetries of the square and the quaternion units share one table.

The program builds D_4 as permutations of the corners 0..3 of a square and Q_8 as the units +-1, +-i, +-j, +-k with
the quaternion product. For each group it finds the classes, the center, and the characters: the four linear
characters through G/Z(G), which is C_2 x C_2, and the character of degree 2 that is 2, -2 on the center and 0
elsewhere. It checks orthonormality, that the two tables agree under the bijection of the figure, and that D_4 has
five elements of order 2 while Q_8 has one.
"""

import itertools
import math

from mhb.figlib import FULL, figure

# D_4 on the corners 0, 1, 2, 3 of a square, in counterclockwise order.
R = (1, 2, 3, 0)
S = (3, 2, 1, 0)


def pmul(p, q):
    return tuple(p[q[i]] for i in range(4))


D4 = {(0, 1, 2, 3)}
while True:
    new = D4 | {pmul(a, b) for a in D4 for b in (R, S)}
    if new == D4:
        break
    D4 = new
assert len(D4) == 8

# Q_8: a unit is (sign, axis) with axis 0 = 1, 1 = i, 2 = j, 3 = k.
TAB = {(0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3), (1, 0): (1, 1), (2, 0): (1, 2), (3, 0): (1, 3),
       (1, 1): (-1, 0), (2, 2): (-1, 0), (3, 3): (-1, 0), (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
       (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}


def qmul(a, b):
    s, ax = TAB[(a[1], b[1])]
    return (a[0] * b[0] * s, ax)


Q8 = [(s, ax) for s in (1, -1) for ax in range(4)]


def classes(G, mul, e):
    def inv(g):
        return next(h for h in G if mul(g, h) == e)

    out = []
    for g in sorted(G):
        if not any(g in C for C in out):
            out.append(frozenset(mul(mul(h, g), inv(h)) for h in G))
    return out


def order(g, mul, e):
    n, h = 1, g
    while h != e:
        h, n = mul(h, g), n + 1
    return n


E_D, E_Q = (0, 1, 2, 3), (1, 0)
CD, CQ = classes(D4, pmul, E_D), classes(Q8, qmul, E_Q)
# Columns of the figure: 1, the central element, then the three classes of size 2.
ORDER_D = [frozenset({E_D}), frozenset({pmul(R, R)}), frozenset({R, pmul(R, pmul(R, R))}),
           frozenset({S, pmul(R, pmul(R, S))}), frozenset({pmul(R, S), pmul(S, R)})]
ORDER_Q = [frozenset({E_Q}), frozenset({(-1, 0)}), frozenset({(1, 1), (-1, 1)}), frozenset({(1, 2), (-1, 2)}),
           frozenset({(1, 3), (-1, 3)})]
assert set(ORDER_D) == set(CD) and set(ORDER_Q) == set(CQ)
TABLE = [[1, 1, 1, 1, 1], [1, 1, 1, -1, -1], [1, 1, -1, 1, -1], [1, 1, -1, -1, 1], [2, -2, 0, 0, 0]]
SIZES = [1, 1, 2, 2, 2]
for a in TABLE:
    for b in TABLE:
        assert sum(s * x * y for s, x, y in zip(SIZES, a, b)) == (8 if a is b else 0)
# The linear rows are homomorphisms on both groups (read through the class of each element).
for G, mul, cols in ((D4, pmul, ORDER_D), (Q8, qmul, ORDER_Q)):
    col = {g: j for j, C in enumerate(cols) for g in C}
    for row in TABLE[:4]:
        for a, b in itertools.product(G, G):
            assert row[col[mul(a, b)]] == row[col[a]] * row[col[b]]
assert sum(1 for g in D4 if order(g, pmul, E_D) == 2) == 5
assert sum(1 for g in Q8 if order(g, qmul, E_Q) == 2) == 1

ALT = ("Left: a square with corners 1 to 4, the rotation r by a quarter turn and a mirror line s. Middle: one "
       "character table with two lines of column heads, for D 4: 1, r squared, r, s, r s, and for Q 8: 1, minus 1, "
       "i, j, k; the class sizes are 1, 1, 2, 2, 2; the rows are four rows of signs and the row 2, minus 2, 0, 0, 0. "
       "Right: the units i, j, k on a triangle with arrows i to j to k, for i j = k, j k = i, k i = j.")

HD = ["1", "r^2", "r", "s", "rs"]
HQ = ["1", "-1", "\\pm i", "\\pm j", "\\pm k"]


@figure("a8-ctab-d4-q8", size=(FULL, 2.3), alt=ALT)
def d4q8(c):
    sq = [(0.9 * math.cos(math.pi / 4 + k * math.pi / 2), 0.9 * math.sin(math.pi / 4 + k * math.pi / 2))
          for k in range(4)]
    o = (0.9, 0.2)
    pts = [(o[0] + x, o[1] + y) for x, y in sq]
    c.polygon(pts, color="ink", width=0.8)
    for k, p in enumerate(pts):
        c.point(p, str(k + 1), pos="auto", size="scriptsize")
    c.segment((o[0] - 1.15, o[1]), (o[0] + 1.15, o[1]), color="muted", width=0.5, dash="dashed")
    c.label((o[0] + 1.15, o[1]), "s", pos="right", size="footnotesize", color="muted")
    c.arc(o, 0.35, 10, 80, color="accent", width=0.6, arrow="->")
    c.label((o[0] + 0.35, o[1] + 0.35), "r", pos="above right", size="footnotesize", color="accent")
    c.label((o[0], o[1] - 1.25), "D_4", pos="center", size="footnotesize")
    x0, cw, rh, top = 2.9, 0.9, 0.36, 1.5
    xs = [x0 + 0.5 + cw * (j + 0.5) for j in range(5)]
    for x, a, b, s in zip(xs, HD, HQ, SIZES):
        c.label((x, top), a, pos="center", size="footnotesize")
        c.label((x, top - 0.36), b, pos="center", size="footnotesize")
        c.label((x, top - 0.7), str(s), pos="center", size="scriptsize", color="muted")
    c.label((x0 + 0.1, top), "D_4", pos="center", size="scriptsize", color="muted")
    c.label((x0 + 0.1, top - 0.36), "Q_8", pos="center", size="scriptsize", color="muted")
    line = top - 0.9
    c.segment((x0 - 0.2, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    for i, row in enumerate(TABLE):
        y = line - rh * (i + 0.5)
        for x, v in zip(xs, row):
            c.label((x, y), str(v), pos="center", size="footnotesize", color="accent" if i == 4 else "ink")
    q = (9.3, 0.25)
    tri = [(q[0] + 0.8 * math.cos(math.radians(90 + 120 * k)), q[1] + 0.8 * math.sin(math.radians(90 + 120 * k)))
           for k in range(3)]
    for k, (name, pos) in enumerate(zip("ijk", ("above", "below left", "below right"))):
        c.point(tri[k], name, pos=pos, size="footnotesize")
        a, b = tri[k], tri[(k + 1) % 3]
        c.arrow((a[0] + 0.15 * (b[0] - a[0]), a[1] + 0.15 * (b[1] - a[1])),
                (a[0] + 0.85 * (b[0] - a[0]), a[1] + 0.85 * (b[1] - a[1])), color="accent", width=0.6)
    c.label((q[0], q[1] - 1.25), "Q_8", pos="center", size="footnotesize")
