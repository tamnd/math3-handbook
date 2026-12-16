"""D2, Chapter 8, fig:lbl-relabel. One labelled product of a cyclic permutation and an edge.

The method: the cycle on [3] is 1 -> 3 -> 2 -> 1 and the edge on [2] joins 1 and 2. The program sends the labels of
the cycle to S = {2, 4, 5} and the labels of the edge to T = {1, 3}, in increasing order, and checks that S and T split
[5] and that there are binom(5, 3) = 10 choices of S. The relabelled cycle is 2 -> 5 -> 4 -> 2 and the edge joins 1
and 3.
"""

import math
from math import comb

from mhb.figlib import FULL, figure, style

CYCLE = {1: 3, 3: 2, 2: 1}
EDGE = (1, 2)
S, T = [2, 4, 5], [1, 3]
assert sorted(S + T) == [1, 2, 3, 4, 5] and comb(5, 3) == 10
iota_s = {i + 1: s for i, s in enumerate(S)}
iota_t = {i + 1: t for i, t in enumerate(T)}
NEW_CYCLE = {iota_s[a]: iota_s[b] for a, b in CYCLE.items()}
NEW_EDGE = (iota_t[EDGE[0]], iota_t[EDGE[1]])
assert NEW_CYCLE == {2: 5, 5: 4, 4: 2} and NEW_EDGE == (1, 3)

ALT = ("On the left, a cycle on the labels 1, 2, 3, drawn as three nodes with arrows 1 to 3, 3 to 2 and 2 to 1, and "
       "an edge on the labels 1, 2. An arrow marked with the label sets S = {2, 4, 5} and T = {1, 3} leads to the "
       "right, where the cycle now has the labels 2, 5, 4 with arrows 2 to 5, 5 to 4 and 4 to 2, and the edge joins "
       "1 and 3. Together they form one object on the labels 1 to 5.")

R = 0.21


def node(c, p, k, col):
    c.circle(p, R, color=col, width=style.VECTOR, fill=f"{col}!15")
    c.label(p, str(k), pos="center", size="footnotesize")


def cycle(c, centre, perm, col):
    keys = list(perm)
    order = [keys[0]]
    while len(order) < len(keys):
        order.append(perm[order[-1]])
    ang = {v: 90 + 120 * i for i, v in enumerate(order)}
    rr = 0.62
    pos = {v: (centre[0] + rr * math.cos(math.radians(a)), centre[1] + rr * math.sin(math.radians(a)))
           for v, a in ang.items()}
    for v in order:
        a0, a1 = ang[v] + 22, ang[perm[v]] - 22
        if a1 < a0:
            a1 += 360
        c.arc(centre, rr, a0, a1, color=col, width=style.VECTOR, arrow="->")
    for v in order:
        node(c, pos[v], v, col)


def edge(c, p, q, a, b, col):
    c.segment(p, q, color=col, width=style.CURVE)
    node(c, p, a, col)
    node(c, q, b, col)


@figure("d2-lbl-relabel", size=(FULL * 0.9, 1.45), alt=ALT)
def relabel(c):
    cycle(c, (0, 0), CYCLE, "series1")
    edge(c, (1.45, 0.45), (1.45, -0.45), 1, 2, "series2")
    c.arrow((2.3, 0), (4.3, 0), color="ink", width=style.VECTOR)
    c.label((3.3, 0.05), r"S = \{2, 4, 5\}", pos="above", size="footnotesize", color="series1")
    c.label((3.3, -0.05), r"T = \{1, 3\}", pos="below", size="footnotesize", color="series2")
    cycle(c, (5.4, 0), NEW_CYCLE, "series1")
    edge(c, (6.85, 0.45), (6.85, -0.45), NEW_EDGE[0], NEW_EDGE[1], "series2")
