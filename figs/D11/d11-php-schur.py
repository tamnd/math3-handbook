"""D11, Chapter 5, fig:php-schur. A colouring of the numbers 1 to 5 turned into a colouring of the edges of K6.

Left: the numbers 1 to 5 in two colours, 1 and 4 in the first, 2, 3 and 5 in the second. Right: the complete graph on
the vertices 0 to 5, where the edge {i, j} gets the colour of |i - j|. The method: the program colours the edges,
lists the triangles with three edges of one colour, checks that they are exactly {0, 2, 5} and {0, 3, 5}, both in
the second colour, and checks that each gives a solution of x + y = z in that colour, 2 + 3 = 5.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint as hextint

COL = {1: 0, 2: 1, 3: 1, 4: 0, 5: 1}
EDGE = {(i, j): COL[j - i] for i, j in combinations(range(6), 2)}
MONO = [t for t in combinations(range(6), 3) if len({EDGE[(t[0], t[1])], EDGE[(t[1], t[2])], EDGE[(t[0], t[2])]}) == 1]
assert MONO == [(0, 2, 5), (0, 3, 5)]
assert all(EDGE[(t[0], t[1])] == 1 for t in MONO)
assert sorted({tuple(sorted((t[1] - t[0], t[2] - t[1]))) + (t[2] - t[0],) for t in MONO}) == [(2, 3, 5)]

C0, C1 = "#B45309", "#1D4ED8"
ALT = ("Left: the numbers 1 to 5 in boxes; 1 and 4 are orange, 2, 3 and 5 are blue. Right: six vertices 0 to 5 on a "
       "hexagon, every pair joined by an edge in the colour of the difference of the two vertex numbers: orange "
       "dashed for differences 1 and 4, blue for 2, 3 and 5. The triangle 0, 2, 5 is drawn thick: all three of its "
       "edges are blue, with differences 2, 3 and 5.")


@figure("d11-php-schur", size=(FULL, 2.4), panels=2, alt=ALT)
def schur(left, right):
    s = 0.42
    for k in range(1, 6):
        x = (k - 1) * (s + 0.1)
        col = C0 if COL[k] == 0 else C1
        left.polygon([(x, 0), (x + s, 0), (x + s, s), (x, s)], color=col, width=1.0,
                     fill="#" + hextint(col, 0.75) if COL[k] == 1 else "white")
        left.label((x + s / 2, s / 2), str(k), pos="center", size="footnotesize")
    left.text((1.25, -0.35), "1 and 4: orange, dashed edges", size="footnotesize")
    left.text((1.25, -0.7), "2, 3 and 5: blue, shaded", size="footnotesize")
    left.text((1.25, 1.1), "2 + 3 = 5 in one colour", size="footnotesize")
    P = [(1.1 * math.cos(math.radians(90 - 60 * i)), 1.1 * math.sin(math.radians(90 - 60 * i))) for i in range(6)]
    hot = {(0, 2), (2, 5), (0, 5)}
    for (i, j), k in EDGE.items():
        if (i, j) in hot:
            continue
        right.segment(P[i], P[j], color=C0 if k == 0 else C1, width=0.6, dash="dashed" if k == 0 else "solid")
    for i, j in hot:
        right.segment(P[i], P[j], color=C1, width=2.0)
    for i, p in enumerate(P):
        right.point(p, r=2.2)
        right.label(p, str(i), pos=(90 - 60 * i) % 360, size="footnotesize")
