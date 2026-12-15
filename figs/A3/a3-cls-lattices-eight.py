"""A3, Chapter 12, fig:cls-lattices-eight. The subgroup lattices of the five groups of order 8.

The program builds each group of order 8, finds all its subgroups as the closures of sets of at most three elements,
and joins a subgroup H to a subgroup K one row up when H < K with index 2. It checks the subgroup counts 4, 8, 16, 10
and 6 for Z/8, Z/4 x Z/2, (Z/2)^3, D_4 and Q_8, the same counts that the Go package smallgroups prints.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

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


def closure(t, gens):
    found = [0]
    for x in found:
        for g in gens:
            y = t[x][g]
            if y not in found:
                found.append(y)
    return frozenset(found)


def subgroups(t):
    n = len(t)
    return {closure(t, s) for k in range(4) for s in combinations(range(n), k)}


GROUPS = [(r"\mathbb{Z}/8", direct(8)), (r"\mathbb{Z}/4 \times \mathbb{Z}/2", direct(4, 2)),
          (r"(\mathbb{Z}/2)^3", direct(2, 2, 2)), ("D_4", twist(4, 2, 3)), ("Q_8", quaternion())]
SUBS = [subgroups(t) for _, t in GROUPS]
assert [len(s) for s in SUBS] == [4, 8, 16, 10, 6]
ROWS = [1, 2, 4, 8]


def layout(subs):
    """Rows by order; inside a row, sort by the mean place of the subgroups below, so that edges cross less."""
    pos = {}
    for r, d in enumerate(ROWS):
        row = [h for h in subs if len(h) == d]
        if r:
            row.sort(key=lambda h: (sum(pos[k][0] for k in subs if k < h and len(k) == d // 2) /
                                    max(1, sum(1 for k in subs if k < h and len(k) == d // 2)), sorted(h)))
        else:
            row.sort(key=sorted)
        for i, h in enumerate(row):
            pos[h] = (i - (len(row) - 1) / 2, r)
    return pos


WIDTH = [max(sum(1 for h in s if len(h) == d) for d in ROWS) for s in SUBS]
assert WIDTH == [1, 3, 7, 5, 3]

ALT = ("Five subgroup diagrams side by side, each with four rows for the orders 1, 2, 4 and 8. Z/8 is a single "
       "chain of four nodes. Z/4 x Z/2 has 8 nodes, with three nodes of order 2 and three of order 4. (Z/2)^3 has 16 "
       "nodes, seven of order 2 and seven of order 4, with many crossing edges. D_4 has 10 nodes, five of order 2 and "
       "three of order 4. Q_8 has 6 nodes and only one node of order 2.")

DX, DY = 0.24, 0.62


@figure("a3-cls-lattices-eight", size=(FULL, 2.7), alt=ALT)
def lattices(c):
    x0 = 0.0
    for (name, _), subs, w in zip(GROUPS, SUBS, WIDTH):
        pos = layout(subs)
        cx = x0 + (w - 1) * DX / 2
        place = {h: (cx + p[0] * DX, p[1] * DY) for h, p in pos.items()}
        for h in subs:
            for k in subs:
                if h < k and len(k) == 2 * len(h):
                    c.segment(place[h], place[k], color="muted", width=0.35)
        for h in subs:
            c.point(place[h], color="series1" if len(h) in (1, 8) else "series2", r=1.4)
        c.label((cx, -0.25), name, pos="below", size="footnotesize")
        x0 += (w - 1) * DX + 0.62
    for r, d in enumerate(ROWS):
        c.label((-0.3, r * DY), str(d), pos="left", size="scriptsize", color="muted")
