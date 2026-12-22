"""A9, Chapter 3, fig:nsol-char-p. The shift x and the diagonal map y of k^3 in characteristic 3.

Left panel: e_0, e_1, e_2 on a circle, the arrows of x once around it, and the action of y beside each vector. Right
panel: the three values of [y, x] on the basis. The program computes [y, x] = yx - xy over the integers, checks the
corner entry -2, and checks that [y, x] = x modulo 3. It checks too that x has the only eigenline k(e_0 + e_1 + e_2)
over F_3, so that no eigenvector of y is an eigenvector of x.
"""

import itertools
import math

from mhb.figlib import FULL, figure

P = 3
X = [[1 if r == (c + 1) % P else 0 for c in range(P)] for r in range(P)]   # x e_c = e_{c+1}
Y = [[c if r == c else 0 for c in range(P)] for r in range(P)]             # y e_c = c e_c


def mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(P)) for c in range(P)] for r in range(P)]


YX, XY = mul(Y, X), mul(X, Y)
BR = [[YX[r][c] - XY[r][c] for c in range(P)] for r in range(P)]
assert BR[0][P - 1] == -2                                                   # the corner entry over Q
assert all((BR[r][c] - X[r][c]) % P == 0 for r in range(P) for c in range(P))  # [y, x] = x modulo 3
EIG_X = [v for v in itertools.product(range(P), repeat=P) if any(v)
         and any(all((sum(X[r][k] * v[k] for k in range(P)) - t * v[r]) % P == 0 for r in range(P)) for t in range(P))]
assert sorted(EIG_X) == [(1, 1, 1), (2, 2, 2)]                              # the line of e_0 + e_1 + e_2

ALT = ("Left: three dots e_0, e_1, e_2 on a circle, with curved arrows labeled x from e_0 to e_1, from e_1 to e_2 and "
       "from e_2 back to e_0. Beside the dots: y e_0 = 0, y e_1 = e_1, y e_2 = 2 e_2. Right: three lines, [y, x] e_0 "
       "= e_1, [y, x] e_1 = e_2, and [y, x] e_2 = (0 - 2) e_0 = e_0 modulo 3.")

R = 0.62
ANG = [90 - 120 * i for i in range(P)]
SIDE = ["above", "below right", "below left"]
YLAB = [r"y e_0 = 0", r"y e_1 = e_1", r"y e_2 = 2 e_2"]
LINES = [r"[y, x] e_0 = (1 - 0) e_1 = e_1", r"[y, x] e_1 = (2 - 1) e_2 = e_2",
         r"[y, x] e_2 = (0 - 2) e_0 = e_0"]


@figure("a9-nsol-char-p", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def charp(circle, table):
    pts = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in ANG]
    for i in range(P):
        a0, a1 = ANG[i] - 14, ANG[i] - 106          # clockwise from e_i to e_{i+1}
        arc = [(R * math.cos(math.radians(t)), R * math.sin(math.radians(t)))
               for t in [a0 + (a1 - a0) * k / 30 for k in range(31)]]
        circle.path(arc, color="accent", width=0.7, arrow="->")
        mid = math.radians((a0 + a1) / 2)
        circle.label((1.22 * R * math.cos(mid), 1.22 * R * math.sin(mid)), "x", pos="center", size="footnotesize")
    for i, p in enumerate(pts):
        circle.point(p, f"e_{i}", pos=SIDE[i], color="ink")
        circle.label((0.45 * p[0], 0.45 * p[1]), YLAB[i], pos="center", size="scriptsize")
    for k, line in enumerate(LINES):
        table.label((0, -0.36 * k), line, pos="right", size="footnotesize")
    table.text((0, -0.36 * 3), "since $-2 = 1$ modulo $3$; so $[y, x] = x$", pos="right", size="footnotesize")
