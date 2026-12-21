"""D4, Chapter 4, fig:gnp-coupling. The coupling of G(n, p) and G(n, p') by one uniform number on each pair.

The method: the program draws a uniform number U_e for each of the 15 pairs of 6 vertices, from a seeded generator, and
takes the first seed from 1 on for which 4 numbers are at most p = 0.3 and 4 more lie in (0.3, 0.6]. Panel (a) shows
the numbers on a line, one row for each pair, with the levels p and p'. Panel (b) draws G_p, the pairs with
U_e <= p, solid, and the pairs of G_p' that are not in G_p dashed. The program checks that G_p is a subgraph of G_p'.
"""

import math
import random
from itertools import combinations

from mhb.figlib import FULL, figure, style

N, P, Q = 6, 0.3, 0.6
PAIRS = list(combinations(range(N), 2))
for SEED in range(1, 1000):
    rng = random.Random(SEED)
    U = {e: rng.random() for e in PAIRS}
    LOW = [e for e in PAIRS if U[e] <= P]
    MID = [e for e in PAIRS if P < U[e] <= Q]
    if len(LOW) == 4 and len(MID) == 4:
        break
GP = set(LOW)
GQ = {e for e in PAIRS if U[e] <= Q}
assert GP <= GQ and len(GQ) == 8 and len(PAIRS) == 15
POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N))
       for v in range(N)}
ORDER = sorted(PAIRS, key=lambda e: U[e])

ALT = ("(a) Fifteen dots, one for each pair of six vertices. Each dot sits at its number along a horizontal axis "
       "from 0 to 1, and the dots rise from bottom to top in the order of the numbers. Dashed vertical lines mark "
       "p = 0.3 and p' = 0.6. Four dots lie left of p, four lie between p and p', and seven hollow dots lie right "
       "of p'. (b) Six vertices on a circle. The four pairs left of p are solid edges, and the four pairs between p "
       "and p' are dashed edges; together they form the larger graph.")


@figure("d4-gnp-coupling", size=(FULL, 2.0), panels=2, share=False, aspect="auto", ratios=(1.6, 1), alt=ALT)
def coupling(a, b):
    a.axes(0, 1, 0, 16, xlabel="U_e", ylabel="", xticks=[0, P, Q, 1], yticks=(), xticklabels=["0", "p", "p'", "1"])
    for x in (P, Q):
        a.segment((x, 0), (x, 15.6), color="muted", dash="dashed", width=style.CTRL)
    for i, e in enumerate(ORDER):
        col = "accent" if U[e] <= P else "ink" if U[e] <= Q else "muted"
        a.point((U[e], i + 1), r=1.8, color=col, hollow=U[e] > Q)
    a.caption = "one number on each pair"
    for e in PAIRS:
        if e in GP:
            b.segment(POS[e[0]], POS[e[1]], color="accent", width=style.CURVE)
        elif e in GQ:
            b.segment(POS[e[0]], POS[e[1]], color="ink", dash="dashed", width=style.CTRL)
    for v in range(N):
        b.point(POS[v], r=2.2)
    b.caption = r"$G_p \subseteq G_{p'}$"
