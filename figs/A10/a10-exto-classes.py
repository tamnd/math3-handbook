"""A10, Chapter 5, fig:exto-classes. The three classes of extensions of Z/3 by Z/3.

An element of E_k is a pair (a, b) for a e + b u with 0 <= a, b < 3, and 3 e = k u. The program adds e again and again
and finds the order of e.
"""

from mhb.figlib import FULL, figure

P = 3


def add_e(k, v):
    a, b = v
    return (a + 1, b) if a + 1 < P else (0, (b + k) % P)


def order(k):
    v, n = add_e(k, (0, 0)), 1
    while v != (0, 0):
        v, n = add_e(k, v), n + 1
    return n


assert [order(k) for k in range(P)] == [3, 9, 9]
GROUP = {3: r"\mathbb{Z}/3 \oplus \mathbb{Z}/3", 9: r"\mathbb{Z}/9"}
ALT = ("Three panels for k = 0, 1, 2. Each panel has three columns with three points. The left column has the "
       "elements 0, u, 2u. Colored arrows go from 0 to e, from e to 2e, and from 2e back to the left column. They "
       "end at 0 for k = 0, at u for k = 1 and at 2u for k = 2. The groups are Z/3 plus Z/3, Z/9 and Z/9.")
DY, GAP = 0.8, 3.3


def bend(p, m, q, n=24):
    """The quadratic curve from p to q with the control point m, cut near its ends."""
    out = []
    for i in range(n + 1):
        t = 0.05 + 0.9 * i / n
        out.append(tuple((1 - t) ** 2 * p[j] + 2 * t * (1 - t) * m[j] + t * t * q[j] for j in (0, 1)))
    return out


@figure("a10-exto-classes", size=(FULL, 2.3), alt=ALT)
def classes(c):
    for k in range(P):
        X = k * GAP
        lo, hi = -0.22, 2 * DY + 0.22
        c.region([(X - 0.2, lo), (X + 0.2, lo), (X + 0.2, hi), (X - 0.2, hi)], color="light")
        for a in range(P):
            for b in range(P):
                c.point((X + a, b * DY), color="ink")
        for b, t in enumerate(("0", "u", "2u")):
            c.label((X - 0.2, b * DY), t, pos="left", size="small")
        for a, t in ((1, "e"), (2, "2e")):
            c.label((X + a, 0), t, pos="below", size="small")
        v = (0, 0)
        for _ in range(P):
            w = add_e(k, v)
            p, q = (X + v[0], v[1] * DY), (X + w[0], w[1] * DY)
            if w[0]:
                c.arrow((p[0] + 0.1, p[1]), (q[0] - 0.1, q[1]), color="accent", width=1.1)
            else:
                m = {0: (X + 1, -1.25), 1: (X + 1.15, 0.85), 2: (X + 1.75, 1.75 * DY)}[k]
                c.path(bend(p, m, q), color="accent", width=1.1, arrow="->")
            v = w
        assert v == (0, k)
        c.label((X + 0.9, 2 * DY + 0.55), f"k = {k}", pos="center")
        c.label((X + 0.9, -1.05), r"E_{%d} \cong %s" % (k, GROUP[order(k)]), pos="center")
