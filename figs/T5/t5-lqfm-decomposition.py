"""T5, Chapter 11, fig:lqfm-decomposition. A quadratic form with Witt index 3: three hyperbolic planes and Q_0.

The program checks the model Q = x_1y_1 + x_2y_2 + x_3y_3 + z^2 + w^2 over the rational numbers: e_i and f_i are zeros,
B(e_i, f_i) = 1/2, all other products are 0, and Q is 0 on the span of the e_i.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

M = 3


def q(v):
    return sum(v[2 * i] * v[2 * i + 1] for i in range(M)) + v[6] ** 2 + v[7] ** 2


def b(v, w):
    return Fraction(q([s + t for s, t in zip(v, w)]) - q(v) - q(w), 2)


UNIT = [[int(i == j) for j in range(8)] for i in range(8)]
E, F = UNIT[0:6:2], UNIT[1:6:2]
assert all(q(v) == 0 for v in E + F)
assert all(b(E[i], F[j]) == Fraction(int(i == j), 2) and b(E[i], E[j]) == b(F[i], F[j]) == 0
           for i in range(M) for j in range(M))
assert all(q([t[0], 0, t[1], 0, t[2], 0, 0, 0]) == 0 for t in itertools.product(range(-2, 3), repeat=3))

ALT = ("Four boxes in a row, with the sign of the orthogonal sum between them. The first three have the name H and two "
       "crossing lines with the vectors e_i and f_i. A band goes through the three vectors e_1, e_2, e_3. The last "
       "box is Q_0.")


@figure("t5-lqfm-decomposition", size=(FULL, 1.75), alt=ALT)
def plot(c):
    c.view(-1.6, 14.8, -2.35, 2.9)
    w, step = 1.35, 4.0
    c.region([(-1.35, 0.92), (2 * step + 1.35, 0.92), (2 * step + 1.35, 1.72), (-1.35, 1.72)], color="accent", k=0.7)
    for i in range(M + 1):
        x = step * i
        last = i == M
        c.rounded_rect(x - w, -1.75, x + w, 1.95, 0.15, color="accent" if last else "ink", width=0.9,
                       fill=tint("accent", 0.7) if last else None)
        c.label((x, 2.45), "Q_0" if last else "H", pos="center", size="small", gap=0)
        if i < M:
            c.label((x + step / 2, 0), r"\perp", pos="center", gap=0)
            o = (x - 0.75, -1.15)
            c.segment((x - 0.75, -1.55), (x - 0.75, 1.75), color="muted", width=0.5)
            c.segment((x - 1.15, -1.15), (x + 1.2, -1.15), color="muted", width=0.5)
            c.arrow(o, (x - 0.75, 1.05), color="accent", width=1.0)
            c.arrow(o, (x + 0.95, -1.15), color="ink", width=1.0)
            c.label((x - 0.2, 1.32), rf"e_{i + 1}", pos="center", size="footnotesize", gap=0)
            c.label((x + 0.8, -0.72), rf"f_{i + 1}", pos="center", size="footnotesize", gap=0)
