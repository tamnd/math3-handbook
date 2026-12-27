"""A15, Chapter 4, fig:tnsf-abelian. The Sylow 3-subgroup of S_3 x Z/3 and the transfer to it.

The program computes the transfer with permutations of six points: S_3 on 0, 1, 2 and Z/3 on 3, 4, 5."""

from itertools import permutations

from mhb.figlib import WIDE, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(sorted(range(6), key=lambda i: p[i]))


def elem(i, j):      # the element (a^i, z^j) of P
    return tuple((x + i) % 3 for x in range(3)) + tuple(3 + (x + j) % 3 for x in range(3))


P = {elem(i, j): (i, j) for i in range(3) for j in range(3)}
G = [p + tuple(3 + (x + j) % 3 for x in range(3)) for p in permutations(range(3)) for j in range(3)]
T = [elem(0, 0), (1, 0, 2, 3, 4, 5)]
assert len(G) == 18 and all(sum(mul(inv(t), g) in P for t in T) == 1 for g in G)


def transfer(g):
    v = elem(0, 0)
    for t in T:
        x = mul(g, t)
        u = next(u for u in T if mul(inv(u), x) in P)
        v = mul(v, mul(inv(u), x))
    return P[v]


V = {P[g]: transfer(g) for g in P}
assert V == {(i, j): (0, 2 * j % 3) for i in range(3) for j in range(3)}
TAU = {P[g]: P[mul(mul(T[1], g), inv(T[1]))] for g in P}
assert TAU == {(i, j): (-i % 3, j) for i in range(3) for j in range(3)}
AT = {0: 0, 1: 1, 2: -1}
ALT = ("Left: nine points in three rows and three columns. The middle row and the middle column are the two axes. In each row a curved double arrow "
       "joins the left point and the right point. Right: the three rows as long boxes and the three points of the vertical axis as dots. "
       "Arrows go from the top row to the lowest dot, from the middle row to the middle dot, and from the lowest row to the top dot.")


@figure("a15-tnsf-abelian", size=(WIDE, 2.5), alt=ALT)
def abelian(c):
    d = 1.15
    c.segment((-1.75, 0), (1.75, 0), color="muted", width=0.8)
    c.segment((0, -1.75), (0, 1.75), color="accent", width=1.2)
    c.label((1.75, 0), r"P \cap G'", pos="right", size="small")
    c.label((0, 1.8), r"P \cap Z(N)", pos="above", color="accent", size="small")
    for (i, j), (k, m) in TAU.items():
        x, y = d * AT[i], d * AT[j]
        if AT[i] == -1:
            x1 = d * AT[k]
            assert (AT[k], m) == (1, j)
            c.path([(x + 0.1 + t * (x1 - x - 0.2), y + 0.1 + 4 * 0.24 * t * (1 - t)) for t in (n / 24 for n in range(25))],
                   width=0.9, arrow="<->")
        c.point((x, y), color="accent" if i == 0 else "ink", r=2.8)
    x0, x1 = 4.6, 8.2
    for j in range(3):
        y = d * AT[j]
        c.rounded_rect(x0 - 0.75, y - 0.27, x0 + 0.75, y + 0.27, 0.12, color="muted", width=0.8, fill=tint("accent", 0.9))
        for i in range(3):
            c.point((x0 + 0.5 * AT[i], y), color="accent" if i == 0 else "ink", r=2.2)
        z = d * AT[V[(0, j)][1]]
        c.arrow((x0 + 0.87, y), (x1 - 0.15, z), width=1.0)
        c.point((x1, y), color="accent", r=2.8)
    c.segment((x1, -1.75), (x1, 1.75), color="accent", width=1.2)
    c.label(((x0 + x1) / 2, 1.45), "V", pos="center", size="small")
