"""F10, Chapter 4, fig:gira-split. A map from seven points into a sum splits its domain.

The sum X_1 + X_2 has three points in X_1 and two in X_2. A map f sends four points of Y into X_1 and three into
X_2. The program computes the pullback of each injection along f, as the pairs (y, x) with f(y) = i_k(x), checks
that its projection to Y is the part f^{-1}(X_k), and checks that the two parts form a partition of Y.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = [(1, 0), (1, 1), (1, 2), (2, 0), (2, 1)]
F = {0: (1, 0), 1: (1, 0), 2: (1, 1), 3: (1, 2), 4: (2, 0), 5: (2, 1), 6: (2, 1)}
Y = sorted(F)
assert len(Y) == 7

PB = {k: {(y, x) for y in Y for x in range(3 if k == 1 else 2) if F[y] == (k, x)} for k in (1, 2)}
PART = {k: {y for y, _ in PB[k]} for k in (1, 2)}
assert PART[1] == {y for y in Y if F[y][0] == 1} and len(PART[1]) == 4
assert PART[1] | PART[2] == set(Y) and not PART[1] & PART[2]
for k in (1, 2):                       # the pullback maps one to one onto its part
    assert len(PB[k]) == len(PART[k])

ALT = ("Seven points in a column on the left form the set Y. On the right, three points in an upper box form X 1 "
       "and two points in a lower box form X 2. An arrow goes from each point of Y to its image. The four upper "
       "points of Y, which go to X 1, are on one shaded band, and the three lower points, which go to X 2, are on "
       "a second band with a different shade.")

YAT = {y: (0.0, 3.0 - 0.5 * y) for y in Y}
XAT = {(1, 0): (3.0, 3.0), (1, 1): (3.0, 2.5), (1, 2): (3.0, 2.0), (2, 0): (3.0, 0.75), (2, 1): (3.0, 0.0)}


def band(c, ys, color):
    top, bot = max(ys) + 0.25, min(ys) - 0.25
    c.region([(-0.35, bot), (0.35, bot), (0.35, top), (-0.35, top)], color=color)


@figure("f10-gira-split", size=(FULL * 0.62, 2.3), alt=ALT)
def split(c):
    band(c, [YAT[y][1] for y in PART[1]], "accent")
    band(c, [YAT[y][1] for y in PART[2]], "muted")
    c.rounded_rect(2.7, 1.75, 3.3, 3.25, 0.15, color="ink", width=0.6)
    c.rounded_rect(2.7, -0.25, 3.3, 1.0, 0.15, color="ink", width=0.6)
    for y in Y:
        c.point(YAT[y])
        p, q = np.array(YAT[y]), np.array(XAT[F[y]])
        d = (q - p) / np.linalg.norm(q - p)
        c.arrow(p + 0.12 * d, q - 0.12 * d, color="muted", width=0.6)
    for x in X:
        c.point(XAT[x])
    c.label((0.0, 3.3), "Y", pos="above")
    c.label((3.3, 2.5), "X_1", pos="right", gap=4)
    c.label((3.3, 0.375), "X_2", pos="right", gap=4)
    c.label((-0.35, 2.25), "f^{-1}(X_1)", pos="left", size="footnotesize")
    c.label((-0.35, 0.5), "f^{-1}(X_2)", pos="left", size="footnotesize")
    c.label((1.5, 3.1), "f", pos="above")
