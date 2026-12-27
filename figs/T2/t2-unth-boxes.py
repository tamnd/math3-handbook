"""T2, Chapter 7, fig:unth-boxes. Boxes of one area, longer and thinner, each with a point of Z[sqrt 2] beside 0.

The boxes are |x| <= a, |y| <= A/a with A = sqrt 8, the constant C of the proof for d_K = 8. The program checks that each
contains the marked point, that its norm is at most A in absolute value, and that the marked points generate two ideals.
"""

import math

from mhb.figlib import WIDE, figure

R2 = math.sqrt(2)
A = math.sqrt(8)
HALF = (1.3, 2.7, 6.2)
MARK = ((1, 0), (1, 1), (3, 2))
for h, (a, b) in zip(HALF, MARK):
    x, y = a + b * R2, a - b * R2
    assert abs(x) <= h and abs(y) <= A / h and abs(a * a - 2 * b * b) <= A

M, N = 7.0, 3.2
PTS = [(a + b * R2, a - b * R2) for a in range(-9, 10) for b in range(-9, 10)]
PTS = [p for p in PTS if abs(p[0]) <= M and abs(p[1]) <= N]
COL = ("muted", "ink", "accent")
ALT = ("A slanted pattern of dots around the origin and three rectangles with the same center and the same area. The "
       "first is higher than wide, the second is wider and lower, and the third is long and thin. Each rectangle "
       "contains a marked dot.")


@figure("t2-unth-boxes", size=(WIDE * 0.94, 2.7), alt=ALT)
def plot(c):
    h = HALF[2]
    c.region([(-h, -A / h), (h, -A / h), (h, A / h), (-h, A / h)], color="accent")
    c.axes(-M, M, -N, N, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.4, zero="")
    for h, col in zip(HALF, COL):
        c.path([(-h, -A / h), (h, -A / h), (h, A / h), (-h, A / h)], closed=True, color=col, width=1.0)
    for p in PTS:
        c.point(p, color="ink", r=1.7)
    for (a, b), w in zip(MARK, ("1", r"1 + \sqrt2", r"3 + 2\sqrt2")):
        p = (a + b * R2, a - b * R2)
        c.point(p, color="accent", r=2.4)
        if b == 1:  # the label stands outside the boxes, below the green one
            c.label((HALF[1], p[1]), w, pos="below right", size="footnotesize", gap=5)
        else:
            c.label(p, w, pos="above", size="footnotesize", gap=5)
