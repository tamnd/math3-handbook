"""D4, Chapter 11, fig:drnd-game. A Maker-Breaker game on the edges of K_6 with the copies of K_4 as winning sets.

The points are the 15 edges of K_6 in lexicographic order, and the winning sets are the edge sets of the 15 copies of
K_4, each of 6 edges, so Phi_0 = 15/64. Maker moves first. Both players claim a free point of largest weight, the sum
of 2^{-f(A)} over the alive sets A through the point, where f(A) is the number of free points of A; for Breaker this
is alg:drnd-breaker, as BreakerMove in examples/D4/derandom does. A tie goes to the first edge in lexicographic order.
The program checks the moves, that the potential rises to 21/64 after the first move and is 0 from move 8 on, that
after each round it is at most its value before, and that Maker ends with 8 edges and no K_4.
"""

from fractions import Fraction
from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

EDGES = list(combinations(range(6), 2))
SETS = [[EDGES.index(e) for e in combinations(q, 2)] for q in combinations(range(6), 4)]
FREE, MAKER, BREAKER = 0, 1, 2


def potential(owner):
    return sum((Fraction(1, 2 ** sum(owner[x] == FREE for x in a)) for a in SETS
                if all(owner[x] != BREAKER for x in a)), Fraction(0))


def best(owner):
    w = [Fraction(0)] * len(owner)
    for a in SETS:
        if any(owner[x] == BREAKER for x in a):
            continue
        f = sum(owner[x] == FREE for x in a)
        for x in a:
            if owner[x] == FREE:
                w[x] += Fraction(1, 2 ** f)
    free = [x for x in range(len(owner)) if owner[x] == FREE]
    return max(free, key=lambda x: (w[x], -x))


owner = [FREE] * len(EDGES)
PHI, MOVES = [potential(owner)], []
for t in range(len(EDGES)):
    x = best(owner)
    owner[x] = MAKER if t % 2 == 0 else BREAKER
    MOVES.append(EDGES[x])
    PHI.append(potential(owner))

assert len(SETS) == 15 and PHI[0] == Fraction(15, 64)
assert MOVES == [(0, 1), (0, 2), (1, 3), (1, 4), (3, 5), (1, 5), (3, 4), (4, 5), (0, 3), (0, 4), (0, 5), (1, 2),
                 (2, 3), (2, 4), (2, 5)]
assert PHI[1] == max(PHI) == Fraction(21, 64)
assert all(p == 0 for p in PHI[8:]) and PHI[7] > 0
assert all(PHI[t + 2] <= PHI[t] for t in range(1, len(PHI) - 2, 2))
assert owner.count(MAKER) == 8 and not any(all(owner[x] == MAKER for x in a) for a in SETS)

ALT = ("Two panels. (a) The complete graph on 6 vertices placed on a hexagon. The 8 edges of Maker are solid and "
       "thick, the 7 edges of Breaker are dashed and thin. (b) A step plot of the potential against the move number, "
       "from 0 to 15. It starts at 15/64, rises to 21/64 after the first move, falls and rises in turn, and is 0 from "
       "move 8 on.")


def pos(v):
    a = pi / 2 + 2 * pi * v / 6
    return (cos(a), sin(a))


@figure("d4-drnd-game", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1, 1.6), alt=ALT)
def game(a, b):
    for x, (u, v) in enumerate(EDGES):
        if owner[x] == MAKER:
            a.segment(pos(u), pos(v), color="accent", width=1.6)
        else:
            a.segment(pos(u), pos(v), color="muted", width=0.6, dash="dashed")
    for v in range(6):
        a.point(pos(v), color="ink", r=2.2)
        a.label(pos(v), str(v), pos="above" if pos(v)[1] > 0.6 else "below" if pos(v)[1] < -0.6 else
                "left" if pos(v)[0] < 0 else "right", size="scriptsize")
    a.caption = "the end"
    # y is 64 times the potential divided by 3, so that the two axes have units of one size
    b.axes(0, 15.5, 0, 7.6, xlabel="t", ylabel="", xticks=[0, 5, 10, 15], yticks=[0, 5, 7],
           yticklabels=["0", r"\tfrac{15}{64}", r"\tfrac{21}{64}"])
    pts = []
    for t, p in enumerate(PHI):
        pts.append((t, float(p) * 64 / 3))
        if t < len(EDGES):
            pts.append((t + 1, float(p) * 64 / 3))
    b.polyline(pts, color="accent", width=style.CURVE)
    for t, p in enumerate(PHI):
        b.point((t, float(p) * 64 / 3), color="accent", r=1.5)
    b.caption = "the potential"
