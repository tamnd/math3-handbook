"""D11, Chapter 6, fig:dbc-opening. The Fano plane and its incidence matrix.

Left: seven points and seven lines, the three sides of a triangle, its three medians and the circle through the
midpoints of its sides. Right: the incidence matrix, a row for each line and a column for each point, with a 1
where the point lies on the line, and the row and column sums. The method: the program builds the points from the
triangle, reads off the lines as the sets of three points that the drawing joins, and checks that each line has
3 points, each point lies on 3 lines, each two points lie on exactly one line, and 7 * 3 = 21 = C(7, 2).
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

H = math.sqrt(3)
A, B, C = (0.0, 0.0), (2.0, 0.0), (1.0, H)


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


O = (1.0, H / 3)
# Points 1 to 7: the top, the two bottom corners, the three midpoints and the centre.
PT = {1: C, 2: A, 3: B, 4: mid(A, C), 5: mid(B, C), 6: mid(A, B), 7: O}
SIDES = [(2, 4, 1), (3, 5, 1), (2, 6, 3)]
MEDIANS = [(1, 7, 6), (2, 7, 5), (3, 7, 4)]
CIRCLE = (4, 5, 6)


def collinear(i, j, k):
    (x1, y1), (x2, y2), (x3, y3) = PT[i], PT[j], PT[k]
    return abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) < 1e-9


assert all(collinear(*t) for t in SIDES + MEDIANS)
R = math.dist(O, PT[4])
assert all(abs(math.dist(O, PT[i]) - R) < 1e-9 for i in CIRCLE)
LINES = sorted(tuple(sorted(t)) for t in SIDES + MEDIANS + [CIRCLE])
assert LINES == [(1, 2, 4), (1, 3, 5), (1, 6, 7), (2, 3, 6), (2, 5, 7), (3, 4, 7), (4, 5, 6)]
for p, q in itertools.combinations(range(1, 8), 2):
    assert sum(p in L and q in L for L in LINES) == 1
ROW = [len(L) for L in LINES]
COL = [sum(p in L for L in LINES) for p in range(1, 8)]
assert ROW == [3] * 7 and COL == [3] * 7
assert sum(ROW) == sum(COL) == 21 == math.comb(7, 2)

ALT = ("Left: a triangle with its three medians and a circle through the midpoints of its sides. Seven dots, "
       "numbered 1 to 7, sit at the corners, the midpoints and the centre. Right: a table of 7 rows for the lines "
       "and 7 columns for the points. Each row has three cells with a 1, shaded, and the rest are empty. The row "
       "sums on the right and the column sums below are all 3, and both add up to 21.")


@figure("d11-dbc-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(left, right):
    s = 1.15
    P = {i: (x * s, y * s) for i, (x, y) in PT.items()}
    left.polygon([P[1], P[2], P[3]], color="ink", width=0.9)
    for a, _, b in MEDIANS:
        left.segment(P[a], P[b], color="ink", width=0.9)
    left.circle(P[7], R * s, color="accent", width=1.0)
    pos = {1: "above", 2: "below left", 3: "below right", 4: "left", 5: "right", 6: "below", 7: "above right"}
    for i, p in P.items():
        left.point(p, label=str(i) if i != 7 else None, pos=pos[i], r=2.2)
    left.label(P[7], "7", pos="right", gap=9)
    S = 0.27
    for r, L in enumerate(LINES):
        y = (6 - r) * S
        for k in range(7):
            x = k * S
            on = (k + 1) in L
            right.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                          fill=tint("accent", 0.7) if on else "white")
            if on:
                right.label((x + S / 2, y + S / 2), "1", pos="center", size="scriptsize")
        right.label((-0.05, y + S / 2), "".join(map(str, L)), pos="left", size="scriptsize", math=False)
        right.label((7 * S + 0.12, y + S / 2), str(ROW[r]), pos="right", size="scriptsize")
    for k in range(7):
        right.label((k * S + S / 2, 7 * S + 0.02), str(k + 1), pos="above", size="scriptsize")
        right.label((k * S + S / 2, -0.08), str(COL[k]), pos="below", size="scriptsize")
    right.label((7 * S + 0.12, -0.08), "21", pos="right", size="scriptsize")
