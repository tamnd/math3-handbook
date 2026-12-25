"""N9, Chapter 6, fig:pwv-parallelogram. The parallelogram rule for c = 1, (x, t) = (2, 0.5), alpha = 1.5, beta = 1.

The program checks that the sides have the slopes 1 and -1 and checks the rule for a sum F(x + t) + G(x - t).
"""

import math

from mhb.figlib import WIDE, figure

X, T, AL, BE = 2.0, 0.5, 1.5, 1.0
P = (X, T)
Q = (X + AL, T + AL)
R = (X - BE, T + BE)
S = (X + AL - BE, T + AL + BE)


def u(p):
    return math.sin(p[0] + p[1]) + (p[0] - p[1]) ** 3


assert abs(u(P) + u(S) - u(Q) - u(R)) < 1e-12
for a, b, m in ((P, Q, 1), (R, S, 1), (P, R, -1), (Q, S, -1)):
    assert abs((b[1] - a[1]) / (b[0] - a[0]) - m) < 1e-12

ALT = ("A rectangle standing on a corner, with sides of slope 1 and -1, over the x axis with the t axis upward. The "
       "lowest corner (2, 0.5) and the highest corner (2.5, 3) are filled dots, the left corner (1, 1.5) and the right "
       "corner (3.5, 2) are open dots. The sides carry the lengths alpha and beta in time.")


@figure("n9-pwv-parallelogram", size=(WIDE * 0.7, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.axes(0, 4.4, 0, 3.4, xlabel="x", ylabel="t", xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.25, zero="")
    c.region([P, Q, S, R], color="accent")
    c.path([P, Q, S, R, P], color="accent", width=1.0)
    c.label(((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2), r"\alpha", pos="below right", size="footnotesize", gap=3)
    c.label(((P[0] + R[0]) / 2, (P[1] + R[1]) / 2), r"\beta", pos="below left", size="footnotesize", gap=3)
    for p, name, pos in ((P, "(x, t)", "below right"), (S, "", "above")):
        c.point(p, color="ink", r=2.2)
        if name:
            c.label(p, name, pos=pos, size="footnotesize", gap=3)
    for p in (Q, R):
        c.point(p, color="ink", hollow=True, r=2.2)
