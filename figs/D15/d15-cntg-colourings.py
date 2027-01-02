"""D15, Chapter 10, fig:cntg-colourings. The map of the proof of prop:cntg-colouring-ratios for C_4 and q = 3.

The program lists the maps from the vertices 1, 2, 3, 4 to the colours a, b, c. It checks that the path 1, 2, 3, 4
has 24 proper colourings, that the cycle C_4 (the path and the last edge e = {4, 1}) has 18, and that the set B of
proper colourings of the path with the same colour at 1 and 4 has 6 elements. For each x in B it recolours the vertex 4
with the one colour that differs from the colours of 3 and 1, checks that the result is a proper colouring of C_4,
and checks that the 6 results are different. So |B| = 6 <= 18 and the ratio is 18/24 = 3/4 >= 1/2.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

COL = "abc"
PATH = [(1, 2), (2, 3), (3, 4)]
CYCLE = PATH + [(4, 1)]


def proper(x, es):
    return all(x[u - 1] != x[v - 1] for u, v in es)


ALLX = ["".join(w) for w in itertools.product(COL, repeat=4)]
P4 = [x for x in ALLX if proper(x, PATH)]
C4 = [x for x in ALLX if proper(x, CYCLE)]
B = [x for x in P4 if x[0] == x[3]]
assert len(P4) == 24 and len(C4) == 18 and len(B) == 6
assert Fraction(len(C4), len(P4)) == Fraction(3, 4) >= Fraction(1, 2)


def image(x):
    free = [k for k in COL if k not in (x[2], x[0])]
    assert len(free) == 1
    return x[:3] + free[0]


IMG = [image(x) for x in B]
assert list(zip(B, IMG)) == [("abca", "abcb"), ("acba", "acbc"), ("bacb", "baca"),
                             ("bcab", "bcac"), ("cabc", "caba"), ("cbac", "cbab")]
assert all(y in C4 for y in IMG) and len(set(IMG)) == 6

POS = {1: (0.0, 0.7), 2: (0.7, 0.7), 3: (0.7, 0.0), 4: (0.0, 0.0)}
SERIES = {"a": "series1", "b": "series2", "c": "series3"}
ANG = {1: 135, 2: 45, 3: -45, 4: -135}

ALT = ("Six pairs of small graphs in two rows of three. In each pair the left graph is the path 1, 2, 3, 4 drawn on "
       "the corners of a square, 1 at the top left, 2 at the top right, 3 at the bottom right and 4 at the bottom "
       "left, with the missing edge from 4 to 1 dotted. Each vertex carries its colour, a letter a, b or c, and the "
       "vertices 1 and 4 have the same colour. An arrow leads to the right graph, the cycle with all four edges, in "
       "which the vertex 4 has a new colour, circled, the one colour that differs from the colours of 3 and 1. The "
       "words of the six pairs are abca to abcb, acba to acbc, bacb to baca, bcab to bcac, cabc to caba, and cbac "
       "to cbab. The six words on the right are all different. Small grey numbers beside the first pair give the "
       "numbers of the vertices.")


def small(c, ox, oy, x, cycle, ring):
    p = {v: (ox + px, oy + py) for v, (px, py) in POS.items()}
    for u, v in PATH:
        c.segment(p[u], p[v], width=style.VECTOR)
    if cycle:
        c.segment(p[4], p[1], width=style.VECTOR)
    else:
        c.segment(p[4], p[1], color="muted", width=style.CTRL, dash="dotted")
    for v in (1, 2, 3, 4):
        k = x[v - 1]
        c.point(p[v], r=2.0, color=SERIES[k])
        c.text(p[v], k, pos=ANG[v], size="footnotesize", gap=6.5 if ring and v == 4 else 2.2, color=SERIES[k])
        if ring and v == 4:
            c.circle(p[v], 0.14, color="ink", width=style.CTRL)
    c.text((ox + 0.35, oy - 0.38), x, pos="below", size="scriptsize")


@figure("d15-cntg-colourings", size=(0.95 * FULL, 2.6), alt=ALT)
def draw(c):
    for i, (x, y) in enumerate(zip(B, IMG)):
        ox, oy = (i % 3) * 3.5, -(i // 3) * 2.0
        small(c, ox, oy, x, False, False)
        c.arrow((ox + 1.0, oy + 0.35), (ox + 1.6, oy + 0.35), color="muted", width=style.CTRL)
        small(c, ox + 1.9, oy, y, True, True)
    for v in (1, 2, 3, 4):
        c.text(POS[v], str(v), pos=180 if v in (1, 4) else 0, size="scriptsize", gap=10, color="muted")
