"""D1, Chapter 15, fig:large-cut. A random cut of the Petersen graph, and the distribution of the cut size.

Panel (a): the Petersen graph (outer cycle 0-4, inner pentagram 5-9, spokes i, i + 5) with each vertex on the light
or the dark side; the edges that join the two sides are thick. Panel (b): the number of the 2^10 choices of the sides
that give each cut size. The method: the program enumerates all 1024 choices, checks that the mean cut size is
15/2 and that the largest cut has 12 edges, and it then draws coin flips from a seeded generator until a choice with a cut of 9 edges comes up, and shows that choice.
"""

import math
import random
from collections import Counter
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style, tint

EDGES = ([(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
         + [(i, i + 5) for i in range(5)])
assert len(EDGES) == 15 and all(sum(v in e for e in EDGES) == 3 for v in range(10))


def cut(side):
    return sum(1 for u, v in EDGES if side[u] != side[v])


ALL = [[(m >> v) & 1 for v in range(10)] for m in range(1 << 10)]
DIST = Counter(cut(s) for s in ALL)
assert F(sum(k * c for k, c in DIST.items()), 1 << 10) == F(15, 2)
assert max(DIST) == 12 and sum(DIST.values()) == 1024

rng = random.Random(15)
while True:
    SIDE = [rng.randrange(2) for _ in range(10)]
    if cut(SIDE) == 9:
        break

POS = {}
for i in range(5):
    a = math.pi / 2 + 2 * math.pi * i / 5
    POS[i] = (1.0 * math.cos(a), 1.0 * math.sin(a))
    POS[i + 5] = (0.5 * math.cos(a), 0.5 * math.sin(a))

ALT = ("Two panels. Left: the Petersen graph, an outer pentagon, an inner five-pointed star and five spokes. Some "
       "vertices are light and some dark; the 9 edges that join a light and a dark vertex are thick, the other 6 thin. "
       "Right: a bar chart of the number of the 1024 choices of sides for each cut size from 0 to 12, centred near "
       "7.5, with a dashed line at the mean 15/2.")


@figure("d1-large-cut", size=(FULL, 2.2), panels=2, aspect="auto", share=False, ratios=(1.0, 1.35), alt=ALT)
def large_cut(a, b):
    a.aspect = "equal"
    for u, v in EDGES:
        across = SIDE[u] != SIDE[v]
        a.segment(POS[u], POS[v], color="accent" if across else "muted",
                  width=style.CURVE * 1.4 if across else style.CONSTR)
    for v in range(10):
        fill = tint("accent", 0.15) if SIDE[v] else "white"
        a.circle(POS[v], 0.085, color="ink", width=0.6, fill=fill, layer=3)
    a.caption = f"a cut with {cut(SIDE)} of the 15 edges"
    top = max(DIST.values())
    b.axes(-0.7, 12.6, 0, top * 1.08, xlabel="k", ylabel="", xticks=list(range(0, 13, 2)),
           yticks=[100, 200], over=4)
    for k in range(13):
        h = DIST.get(k, 0)
        if h:
            b.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, h), (k - 0.35, h)], fill=tint("accent", 0.5),
                      color="accent", width=style.AXIS)
    b.segment((7.5, 0), (7.5, top * 1.08), color="ink", width=style.CTRL, dash="dashed")
    b.label((7.5, top * 1.08), r"15/2", pos="above", size="footnotesize")
    b.caption = "the number of choices of the sides by cut size"
