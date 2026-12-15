"""D1, Chapter 13, fig:odd-cycle-colors. An even cycle takes two colors, an odd cycle needs three.

(a) C6 with the colors 1, 2 in turn. (b) C5 colored 1, 2, 1, 2 from the top, clockwise; the fifth vertex sees both
colors. (c) C5 with three colors. The method: the program places the vertices on a circle, colors them as the text
says, checks that (a) and (c) are proper, and checks by trying all 32 two-colorings that C5 has no proper one.
"""

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def cycle(n):
    pos = [(math.cos(math.pi / 2 - 2 * math.pi * k / n), math.sin(math.pi / 2 - 2 * math.pi * k / n))
           for k in range(n)]
    return pos, [(k, (k + 1) % n) for k in range(n)]


P6, E6 = cycle(6)
P5, E5 = cycle(5)
C6 = {k: 1 + k % 2 for k in range(6)}
C5_TRY = {0: 1, 1: 2, 2: 1, 3: 2}
C5 = {0: 1, 1: 2, 2: 1, 3: 2, 4: 3}
assert proper(E6, C6) and proper(E5, C5)
assert not any(proper(E5, dict(enumerate(c))) for c in itertools.product((1, 2), repeat=5))
assert {C5_TRY[3], C5_TRY[0]} == {1, 2}       # the last vertex sees both colors

ALT = ("Three cycles. (a) A hexagon with vertices colored 1, 2, 1, 2, 1, 2 around. (b) A pentagon colored 1, 2, 1, 2 "
       "clockwise from the top, with the fifth vertex marked by a question mark; its two dashed edges go to a vertex "
       "of color 2 and a vertex of color 1. (c) The pentagon colored 1, 2, 1, 2, 3.")


@figure("d1-odd-cycle-colors", size=(FULL, 1.6), panels=3, alt=ALT)
def odd_cycle(a, b, c):
    for u, v in E6:
        a.segment(P6[u], P6[v], width=0.8)
    for k in range(6):
        vertex(a, P6[k], C6[k], r=0.2)
    a.caption = r"$C_6$: two colors"
    for u, v in E5:
        b.segment(P5[u], P5[v], width=0.8, dash="dashed" if 4 in (u, v) else "solid")
    for k in range(5):
        vertex(b, P5[k], C5_TRY.get(k), r=0.2, text=None if k in C5_TRY else "?")
    b.caption = r"$C_5$: the last vertex is stuck"
    for u, v in E5:
        c.segment(P5[u], P5[v], width=0.8)
    for k in range(5):
        vertex(c, P5[k], C5[k], r=0.2)
    c.caption = r"$C_5$: three colors"
