"""A3, Chapter 12, fig:cls-profiles-twelve. The order profiles of the five groups of order 12.

A grid with one row for each group of order 12 and one column for each possible element order 1, 2, 3, 4, 6, 12. The
disc in a cell has area in proportion to the number of elements of that order, and the number is written in it. The
program builds the five groups, computes the profiles, checks them against the table of the chapter, and checks that
no two rows are equal.
"""

import math

from mhb.figlib import FULL, figure, tint

def table(elems, mul):
    idx = {x: i for i, x in enumerate(elems)}
    t = [[idx[mul(a, b)] for b in elems] for a in elems]
    assert t[0] == list(range(len(elems)))
    return t


def twist(n, m, a):
    """Z/n semidirect Z/m, where the generator of Z/m acts on Z/n as multiplication by a."""
    assert pow(a, m, n) == 1 % n
    els = [(x, y) for y in range(m) for x in range(n)]
    return table(els, lambda u, v: ((u[0] + pow(a, u[1], n) * v[0]) % n, (u[1] + v[1]) % m))


def direct(*ns):
    els = [()]
    for n in ns:
        els = [e + (x,) for e in els for x in range(n)]
    return table(els, lambda u, v: tuple((p + q) % n for p, q, n in zip(u, v, ns)))


UNIT = {("1", u): (1, u) for u in "1ijk"}
UNIT.update({(u, "1"): (1, u) for u in "1ijk"})
UNIT.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"), ("i", "j"): (1, "k"),
             ("j", "k"): (1, "i"), ("k", "i"): (1, "j"), ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"),
             ("i", "k"): (-1, "j")})


def quaternion():
    def mul(a, b):
        s, u = UNIT[(a[1], b[1])]
        return (a[0] * b[0] * s, u)
    return table([(s, u) for u in "1ijk" for s in (1, -1)], mul)


def alternating4():
    def mul(p, q):
        return tuple(p[q[i]] for i in range(4))
    els = [(0, 1, 2, 3)]
    for x in els:
        for g in ((1, 0, 3, 2), (1, 2, 0, 3)):
            y = mul(x, g)
            if y not in els:
                els.append(y)
    return table(els, mul)


def order(t, x):
    k, y = 1, x
    while y != 0:
        k, y = k + 1, t[y][x]
    return k


def profile(t):
    p = {}
    for x in range(len(t)):
        p[order(t, x)] = p.get(order(t, x), 0) + 1
    return dict(sorted(p.items()))


GROUPS = [(r"\mathbb{Z}/12", direct(12), "series1"), (r"\mathbb{Z}/2 \times \mathbb{Z}/6", direct(2, 6), "series1"),
          ("A_4", alternating4(), "series2"), ("D_6", twist(6, 2, 5), "series2"),
          (r"\mathrm{Dic}_3", twist(3, 4, 2), "series2")]
ORDERS = [1, 2, 3, 4, 6, 12]
ROWS = [[profile(t).get(d, 0) for d in ORDERS] for _, t, _ in GROUPS]
assert ROWS == [[1, 1, 2, 2, 2, 4], [1, 3, 2, 0, 6, 0], [1, 3, 8, 0, 0, 0], [1, 7, 2, 0, 2, 0],
                [1, 1, 2, 6, 2, 0]]
assert all(sum(r) == 12 for r in ROWS) and len({tuple(r) for r in ROWS}) == 5

ALT = ("A grid of five rows and six columns. The rows are Z/12, Z/2 x Z/6, A_4, D_6 and Dic_3; the columns are the "
       "element orders 1, 2, 3, 4, 6 and 12. Each cell holds a disc with the number of elements of that order, or a "
       "pale 0 without a disc. Z/12 reads 1, 1, 2, 2, 2, 4. Z/2 x Z/6 reads 1, 3, 2, 0, 6, 0. A_4 reads 1, 3, 8, 0, "
       "0, 0. D_6 reads 1, 7, 2, 0, 2, 0. Dic_3 reads 1, 1, 2, 6, 2, 0.")

DX, DY = 0.62, 0.42


@figure("a3-cls-profiles-twelve", size=(FULL * 0.72, 2.6), alt=ALT)
def grid(c):
    for k, d in enumerate(ORDERS):
        c.label((k * DX, 0.35), str(d), pos="center", size="footnotesize", color="muted")
    c.label((-0.55, 0.35), "order", pos="left", size="footnotesize", color="muted", math=False)
    for r, ((name, _, col), row) in enumerate(zip(GROUPS, ROWS)):
        y = -r * DY
        c.label((-0.55, y), name, pos="left", size="footnotesize")
        for k, h in enumerate(row):
            if h:
                c.circle((k * DX, y), 0.065 * math.sqrt(h) + 0.04, color=col, width=0.4, fill=tint(col, 0.7))
                c.label((k * DX, y), str(h), pos="center", size="scriptsize")
            else:
                c.label((k * DX, y), "0", pos="center", size="scriptsize", color="light")
