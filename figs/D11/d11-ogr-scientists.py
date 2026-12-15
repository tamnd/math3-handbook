"""D11, Chapter 9, fig:ogr-scientists. The seventeen correspondents of IMO 1964, Problem 4.

Left: one correspondent v and the 16 others, with the edge to each coloured by the topic of their letters. Six edges
have the first topic, which is the most that the pigeonhole principle promises: 16 = 3 * 5 + 1. Right: the six
correspondents A that v writes to about the first topic. If two of them also used the first topic, they would form a
triangle with v. So the edges inside A use the other two topics, and six people with two topics hold a triangle of
one topic, drawn thick. The method: the program checks the counts 6, 5, 5 on the left, checks that the colouring on
the right uses two colours and has exactly two triangles of one colour, and checks by a search over all colourings
of K_6 with two colours that each one has such a triangle.
"""

import itertools
import math

from mhb.figlib import FULL, figure

LEFT = [0] * 6 + [1] * 5 + [2] * 5
assert len(LEFT) == 16 and max(LEFT.count(k) for k in range(3)) == 6

PAIRS = list(itertools.combinations(range(6), 2))
# colour 1 on the pentagon 0-1-2-3-4-0 and on 5-0, 5-1; colour 2 elsewhere
ONE = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 5), (1, 5)}
COL = {p: 1 if p in ONE else 2 for p in PAIRS}


def mono(col):
    return [t for t in itertools.combinations(range(6), 3)
            if len({col[p] for p in itertools.combinations(t, 2)}) == 1]


MONO = mono(COL)
assert MONO == [(0, 1, 5)] + [t for t in MONO if t != (0, 1, 5)] and len(MONO) == 2
for mask in range(1 << 15):
    assert mono({p: 1 + (mask >> i & 1) for i, p in enumerate(PAIRS)})
TRI = {p for p in itertools.combinations(MONO[0], 2)}
SER = ["series1", "series2", "series3"]

ALT = ("Left: a dot v at the left and sixteen dots on an arc to its right, each joined to v by an edge in one of three "
       "colours: six in the first colour, five in the second and five in the third. The six dots of the first colour "
       "are circled. Right: six dots on a circle with all fifteen edges in the second and third colours only; the "
       "three edges of a triangle in the second colour are thick.")


@figure("d11-ogr-scientists", size=(FULL, 2.4), panels=2, alt=ALT)
def scientists(left, right):
    v = (0.0, 0.0)
    for i, k in enumerate(LEFT):
        a = math.radians(75 - 150 * i / 15)
        p = (1.6 * math.cos(a), 1.6 * math.sin(a))
        left.segment(v, p, color=SER[k], width=1.1)
        left.point(p, r=2.0)
        if k == 0:
            left.circle(p, 0.09, color="muted", width=0.6)
    left.point(v, r=2.6)
    left.label((-0.2, 0.0), "v", pos="center")
    P = {i: (math.cos(math.radians(90 - 60 * i)), math.sin(math.radians(90 - 60 * i))) for i in range(6)}
    for p, k in COL.items():
        hot = p in TRI
        right.segment(P[p[0]], P[p[1]], color=SER[k], width=2.0 if hot else 0.7)
    for i in range(6):
        right.point(P[i], r=2.4)
