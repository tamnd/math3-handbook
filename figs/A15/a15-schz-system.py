"""A15, Chapter 3, fig:schz-system. The products of the members of a Sylow system of S_3 x D_5 as the corners of a cube."""

from itertools import product

from mhb.figlib import WIDE, figure, tint


def dihedral(n):
    return [tuple((s * k + t) % n for k in range(n)) for s in (1, -1) for t in range(n)]


def mul(g, h):
    return tuple(tuple(p[i] for i in q) for p, q in zip(g, h))


O3, O5 = (0, 1, 2), (0, 1, 2, 3, 4)
P2 = {(a, b) for a in (O3, (0, 2, 1)) for b in (O5, (0, 4, 3, 2, 1))}
P3 = {(tuple((k + t) % 3 for k in range(3)), O5) for t in range(3)}
P5 = {(O3, tuple((k + t) % 5 for k in range(5))) for t in range(5)}


def times(a, b):
    return {mul(g, h) for g in a for h in b}


SYSTEM = [P2, P3, P5]
CUBE = {}
for e in product((0, 1), repeat=3):
    s = {(O3, O5)}
    for i in range(3):
        if e[i]:
            s = times(s, SYSTEM[i])
    assert times(s, s) == s     # each product is a subgroup
    CUBE[e] = len(s)
assert all(times(a, b) == times(b, a) for a in SYSTEM for b in SYSTEM)
assert CUBE[(1, 1, 1)] == 60 and CUBE[(1, 1, 0)] == 12 and CUBE[(1, 0, 1)] == 20 and CUBE[(0, 1, 1)] == 15
NAME = {(0, 0, 0): "1", (1, 0, 0): "P_2", (0, 1, 0): "P_3", (0, 0, 1): "P_5", (1, 1, 0): "P_2P_3", (1, 0, 1): "P_2P_5", (0, 1, 1): "P_3P_5",
        (1, 1, 1): "G"}
ALT = ("A cube that stands on a corner. At the bottom 1. Above it P2 of order 4, P3 of order 3 and P5 of order 5. Above them the products P2P3 "
       "of order 12, P2P5 of order 20 and P3P5 of order 15. At the top G of order 60. The lines from 1 to P2, P3 and P5 have the indices "
       "4, 3 and 5.")


@figure("a15-schz-system", size=(WIDE, 3.0), alt=ALT)
def system(c):
    def at(e):
        return (2.4 * (e[2] - e[0]), 1.35 * sum(e))

    for e in CUBE:
        for i in range(3):
            if e[i] == 0:
                f = tuple(1 if j == i else a for j, a in enumerate(e))
                (x0, y0), (x1, y1) = at(e), at(f)
                c.segment((x0, y0 + 0.27), (x1, y1 - 0.27), color=("accent", "ink", "muted")[i], width=(1.6, 1.0, 1.0)[i])
                if sum(e) == 0:
                    c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(len(SYSTEM[i])), pos=("below left", "right", "below right")[i], size="small")
    for e, n in CUBE.items():
        x, y = at(e)
        w = 0.42 if e == (0, 0, 0) else 0.98
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.1, color="ink", width=0.7, fill=tint("accent", 0.8) if sum(e) == 1 else "white")
        c.label((x, y), NAME[e] if e == (0, 0, 0) else rf"{NAME[e]} : {n}", pos="center", size="small")
