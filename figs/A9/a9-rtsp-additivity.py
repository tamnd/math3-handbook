"""A9, Chapter 6, fig:rtsp-additivity. The moves of L_alpha, alpha = eps_1 - eps_2, on the weights of C^3 (x) C^3.

The program applies E_12 to all nine vectors e_i (x) e_j, and collects the pairs of weights with a nonzero image. It
checks that each move adds alpha, and that there are three moves.
"""

import math

from mhb.figlib import FULL, figure

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]


def key(i, j):
    return tuple(sorted((i, j)))


MOVES = set()
for i in range(3):
    for j in range(3):
        if i == 1:                                        # E_12 maps e_2 to e_1, and e_1 and e_3 to 0
            MOVES.add((key(1, j), key(0, j)))
        if j == 1:
            MOVES.add((key(i, 1), key(i, 0)))
assert MOVES == {((1, 1), (0, 1)), ((0, 1), (0, 0)), ((1, 2), (0, 2))}
POINT = {key(i, j): (EPS[i][0] + EPS[j][0], EPS[i][1] + EPS[j][1]) for i in range(3) for j in range(3)}
for p, q in MOVES:
    assert abs(POINT[q][0] - POINT[p][0] - math.sqrt(3)) < 1e-12 and abs(POINT[q][1] - POINT[p][1]) < 1e-12

ALT = ("Six points that form a triangle pointing down. On the top row from left to right are 2 eps_2, eps_1 + eps_2 and "
       "2 eps_1, with an arrow from each to the next. In the middle row are eps_2 + eps_3 and eps_1 + eps_3, with an "
       "arrow from the first to the second. At the bottom is 2 eps_3, without an arrow.")


@figure("a9-rtsp-additivity", size=(FULL, 2.2), alt=ALT)
def additivity(c):
    for p, q in sorted(MOVES):
        a, b = POINT[p], POINT[q]
        c.arrow((a[0] + 0.12, a[1]), (b[0] - 0.12, b[1]), color="accent", width=1.0)
        c.label(((a[0] + b[0]) / 2, a[1]), r"L_\alpha", pos="below", size="footnotesize", color="accent")
    for (i, j), v in POINT.items():
        c.point(v, r=2.2, color="ink")
        text = rf"2\varepsilon_{i + 1}" if i == j else rf"\varepsilon_{i + 1} + \varepsilon_{j + 1}"
        side = "above" if i != 2 and j != 2 else ("right" if i == j or i == 0 else "left")
        c.label(v, text, pos=side, size="footnotesize")
