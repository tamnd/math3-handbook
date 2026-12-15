"""A3, Chapter 12, fig:cls-profiles-eight. The order profiles of the five groups of order 8.

For each group of order 8 the chart shows how many elements have order 1, 2, 4 and 8. The program builds the five
groups from their multiplication rules, computes the orders of all elements, and checks the profiles: Z/8 is 1, 1, 2,
4; Z/4 x Z/2 is 1, 3, 4, 0; (Z/2)^3 is 1, 7, 0, 0; D_4 is 1, 5, 2, 0; Q_8 is 1, 1, 6, 0. The five profiles differ.
"""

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


GROUPS = [(r"\mathbb{Z}/8", direct(8), "series1"), (r"\mathbb{Z}/4 \times \mathbb{Z}/2", direct(4, 2), "series1"),
          (r"(\mathbb{Z}/2)^3", direct(2, 2, 2), "series1"), ("D_4", twist(4, 2, 3), "series2"),
          ("Q_8", quaternion(), "series2")]
ORDERS = [1, 2, 4, 8]
BARS = [[profile(t).get(d, 0) for d in ORDERS] for _, t, _ in GROUPS]
assert BARS == [[1, 1, 2, 4], [1, 3, 4, 0], [1, 7, 0, 0], [1, 5, 2, 0], [1, 1, 6, 0]]
assert len({tuple(b) for b in BARS}) == 5

ALT = ("Five small bar charts side by side, one for each group of order 8. Each chart has four bars for the element "
       "orders 1, 2, 4 and 8. Z/8 has bars 1, 1, 2, 4. Z/4 x Z/2 has 1, 3, 4, 0. (Z/2)^3 has 1, 7, 0, 0. D_4 has "
       "1, 5, 2, 0. Q_8 has 1, 1, 6, 0. No two charts are the same.")

BW, SY, GAP = 0.22, 0.22, 0.45


@figure("a3-cls-profiles-eight", size=(FULL, 2.4), alt=ALT)
def profiles(c):
    for g, ((name, _, col), bars) in enumerate(zip(GROUPS, BARS)):
        x0 = g * (4 * BW + GAP)
        c.segment((x0 - 0.05, 0), (x0 + 4 * BW + 0.05, 0), color="muted", width=0.4)
        for k, (d, h) in enumerate(zip(ORDERS, bars)):
            x = x0 + k * BW
            if h:
                c.region([(x + 0.02, 0), (x + BW - 0.02, 0), (x + BW - 0.02, h * SY), (x + 0.02, h * SY)],
                         color=col, k=0.55, edge=col, width=0.4)
                c.label((x + BW / 2, h * SY), str(h), pos="above", size="scriptsize", gap=1.0)
            c.label((x + BW / 2, 0), str(d), pos="below", size="scriptsize", gap=1.2, color="muted")
        c.label((x0 + 2 * BW, -0.42), name, pos="below", size="footnotesize")
    c.label((-0.1, -0.12), "d", pos="left", size="scriptsize", color="muted")
