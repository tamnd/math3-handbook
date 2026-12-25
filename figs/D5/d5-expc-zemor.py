"""D5, Chapter 12, fig:expc-zemor. A codeword of weight 6 of the Tanner code of K_8 with the [7, 4, 3] code.

The edges at a vertex are ordered by their other end. The letters 1 lie on the edges of the K_4 on the first four vertices.
The program checks the three parity checks at each vertex.
"""

from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure

DARK = {frozenset(e) for e in combinations(range(4), 2)}
for v in range(8):
    others = [w for w in range(8) if w != v]
    syndrome = 0
    for column, w in enumerate(others, 1):
        if frozenset((v, w)) in DARK:
            syndrome ^= column
    assert syndrome == 0
assert len(DARK) == 6

ALT = ("Eight points on a circle, each joined to all others by light lines. Four neighbouring points on the left are filled, "
       "and the six lines between them are dark.")


@figure("d5-expc-zemor", size=(0.62 * FULL, 2.4), alt=ALT)
def draw(c):
    p = [(cos(pi / 2 + pi / 8 + k * pi / 4), sin(pi / 2 + pi / 8 + k * pi / 4)) for k in range(8)]
    for u, v in combinations(range(8), 2):
        if frozenset((u, v)) not in DARK:
            c.segment(p[u], p[v], color="light", width=0.6)
    for u, v in combinations(range(4), 2):
        c.segment(p[u], p[v], color="accent", width=1.4)
    for k in range(8):
        c.point(p[k], r=3, color="accent" if k < 4 else "muted", hollow=k >= 4)
        c.label(p[k], str(k + 1), pos=(112.5 + 45 * k) % 360, gap=6, size="footnotesize",
                color="accent" if k < 4 else "ink")
