"""D4, Chapter 1, fig:fmm-opening. The quadratic residue tournament on 7 players.

The players are the residues 0, ..., 6 modulo 7, and i beats j when j - i is 1, 2 or 4, the nonzero squares modulo 7.
Panel (a) draws all 21 games as arrows from the winner to the loser. Panel (b) picks three pairs, {0, 1}, {2, 4} and
{3, 6}, and draws for each of them the arrows from its common winner, the player w with i - w and j - w both squares.
The program checks that every one of the 21 pairs has exactly one common winner, so the tournament has property S_2.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

P = 7
SQ = {x * x % P for x in range(1, P)}
assert SQ == {1, 2, 4}


def beats(i, j):
    return (j - i) % P in SQ


for i, j in combinations(range(P), 2):
    assert beats(i, j) != beats(j, i)
WINNERS = {}
for i, j in combinations(range(P), 2):
    w = [x for x in range(P) if beats(x, i) and beats(x, j)]
    assert len(w) == 1
    WINNERS[(i, j)] = w[0]
PAIRS = [(0, 1), (2, 4), (3, 6)]
POS = [(math.sin(2 * math.pi * i / P), math.cos(2 * math.pi * i / P)) for i in range(P)]


def shrink(p, q, gap=0.13):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + dx * gap / d, p[1] + dy * gap / d), (q[0] - dx * gap / d, q[1] - dy * gap / d)


ALT = ("Two panels, each with seven dots on a circle labelled 0 to 6. (a) Arrows for all 21 games: each player beats "
       "the players 1, 2 and 4 steps further around. (b) Three pairs of players are colored, and from the common "
       "winner of each pair two arrows of the same color point to the pair: 6 beats 0 and 1, 1 beats 2 and 4, and 2 "
       "beats 3 and 6.")


@figure("d4-fmm-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    for i in range(P):
        for j in range(P):
            if i != j and beats(i, j):
                p, q = shrink(POS[i], POS[j])
                a.arrow(p, q, color="muted", width=0.6)
    for c in (a, b):
        for i, p in enumerate(POS):
            c.point(p, str(i), pos=(math.degrees(math.atan2(p[1], p[0]))), r=2.2)
    for n, (i, j) in enumerate(PAIRS):
        w = WINNERS[(i, j)]
        col = f"series{n + 1}"
        for x in (i, j):
            p, q = shrink(POS[w], POS[x])
            b.arrow(p, q, color=col, width=1.1)
        b.point(POS[i], color=col, r=2.6)
        b.point(POS[j], color=col, r=2.6)
    a.caption = r"$i$ beats $i + 1$, $i + 2$, $i + 4$"
    b.caption = r"common winners of three pairs"
