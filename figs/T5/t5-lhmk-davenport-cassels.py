"""T5, Chapter 12, fig:lhmk-davenport-cassels. One step of the lemma on the circle x^2 + y^2 = 13."""

from fractions import Fraction as F
from math import sqrt

from mhb.figlib import FULL, figure

N, T, X, Y = 13, 5, (18, 1), (4, 0)
assert X[0] ** 2 + X[1] ** 2 == N * T * T
A = Y[0] ** 2 + Y[1] ** 2 - N
B = 2 * N * T - 2 * (X[0] * Y[0] + X[1] * Y[1])
T1 = A * T + B
X1 = (A * X[0] + B * Y[0], A * X[1] + B * Y[1])
NEW = (F(X1[0], T1), F(X1[1], T1))
assert T1 == 1 and NEW == (-2, 3)
P = (X[0] / T, X[1] / T)

ALT = ("The circle x^2 + y^2 = 13 with the whole points of the plane as small gray dots. The point (18/5, 1/5) on the "
       "circle is near the whole point (4, 0) outside of it. The line through both meets the circle again in (-2, 3).")


@figure("t5-lhmk-davenport-cassels", size=(FULL * 0.75, 3.3), aspect="equal", alt=ALT)
def plot(c):
    c.view(-4.5, 6.6, -4.3, 4.4)
    for i in range(-4, 6):
        for j in range(-4, 5):
            c.point((i, j), color="muted", r=0.7)
    c.circle((0, 0), sqrt(N), color="accent", width=1.1)
    c.segment((-3.4, 3.7), (4.4, -0.2), color="ink", width=0.8)
    c.point(P, color="ink", r=2.0)
    c.point(Y, color="ink", hollow=True, r=2.2)
    c.point((-2, 3), color="ink", r=2.0)
    c.label(P, r"\frac1tx = (\frac{18}5, \frac15)", pos="above right", size="footnotesize", gap=4)
    c.label((4.75, -0.52), "y = (4, 0)", pos="center", size="footnotesize", gap=0)
    c.label((-1.85, 2.42), "(-2, 3)", pos="center", size="footnotesize", gap=0)
    c.label((-3.4, 1.5), "x^2 + y^2 = 13", pos="right", size="footnotesize", color="accent", gap=6)
