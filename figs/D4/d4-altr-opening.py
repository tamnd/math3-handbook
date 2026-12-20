"""D4, Chapter 2, fig:altr-opening. A random 2-coloring of K_8 and the repair that removes one vertex of each
monochromatic K_4.

The method: the program colors the 28 edges of K_8 with a seeded generator and takes the first seed from 1 on for
which exactly two sets of four vertices span a monochromatic K_4, one in each color. It removes from each of these
sets its least vertex that is not in the other set, and checks that the K_6 that remains has no monochromatic K_4.
"""

import math
import random
from itertools import combinations

from mhb.figlib import FULL, figure, style

N, K = 8, 4
RED, BLUE = 0, 1


def coloring(seed):
    rng = random.Random(seed)
    return {e: rng.randrange(2) for e in combinations(range(N), 2)}


def mono(col, vs):
    return [s for s in combinations(sorted(vs), K) if len({col[e] for e in combinations(s, 2)}) == 1]


for SEED in range(1, 1000):
    COL = coloring(SEED)
    BAD = mono(COL, range(N))
    if len(BAD) == 2 and {COL[BAD[0][:2]], COL[BAD[1][:2]]} == {RED, BLUE}:
        break
GONE = [min(set(BAD[0]) - set(BAD[1])), min(set(BAD[1]) - set(BAD[0]))]
REST = [v for v in range(N) if v not in GONE]
assert len(REST) == 6 and not mono(COL, REST)
THICK = {e for s in BAD for e in combinations(s, 2)}
POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N))
       for v in range(N)}

ALT = ("Two drawings of eight dots on a circle with all their joining segments. Each segment is red and solid or "
       "blue and dashed. (a) The six segments among four dots are thick and red, and the six segments among four "
       "other dots are thick and blue; the two sets share one dot. (b) Two dots, one from each set, are hollow and "
       "their segments are gone, and all segments are thin. No four of the six dots left have all their segments "
       "of one color.")


def draw(c, vs, thick):
    for e in combinations(sorted(vs), 2):
        red = COL[e] == RED
        c.segment(POS[e[0]], POS[e[1]], color="series5" if red else "series1", dash="solid" if red else "dashed",
                  width=style.CURVE * 1.6 if e in thick else style.CTRL)


@figure("d4-altr-opening", size=(FULL, 2.3), panels=2, alt=ALT)
def opening(a, b):
    draw(a, range(N), THICK)
    for v in range(N):
        a.point(POS[v], r=2.4)
    a.caption = r"a coloring of $K_8$"
    draw(b, REST, set())
    for v in range(N):
        b.point(POS[v], hollow=v in GONE, r=2.4)
    b.caption = r"after the deletion"
