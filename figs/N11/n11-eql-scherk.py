"""N11, Chapter 11, fig:eql-scherk. Level curves of u = log(cos y / cos x) in the square, and u on the unit circle.

The level curve of the height v > 0 is cos y = e^v cos x. The program checks the equation of the film by difference
quotients at some points.
"""

import math

from mhb.figlib import FULL, figure

H = math.pi / 2


def u(x, y):
    return math.log(math.cos(y) / math.cos(x))


for X, Y in ((0.3, 0.2), (0.9, -0.4), (-0.5, 1.1)):
    D = 1e-3
    P, Q = (u(X + D, Y) - u(X - D, Y)) / (2 * D), (u(X, Y + D) - u(X, Y - D)) / (2 * D)
    XX, YY = (u(X + D, Y) + u(X - D, Y) - 2 * u(X, Y)) / D ** 2, (u(X, Y + D) + u(X, Y - D) - 2 * u(X, Y)) / D ** 2
    XY = (u(X + D, Y + D) + u(X - D, Y - D) - u(X + D, Y - D) - u(X - D, Y + D)) / (4 * D * D)
    assert abs((1 + Q * Q) * XX - 2 * P * Q * XY + (1 + P * P) * YY) < 1e-4

ALT = ("Two pictures. (a) A square with its two diagonals and a dashed circle. Curves run from corner to corner in "
       "each of the four parts between the diagonals and come close to the sides of the square. (b) A wave with two "
       "maxima and two minima over the angle from 0 to two pi, and a dotted wave with the same zeros and a smaller "
       "height, 0.5 in place of about 0.6.")


@figure("n11-eql-scherk", size=(FULL * 0.95, 2.6), panels=2, aspect="auto", ratios=(1, 1.35), alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-2.05, 2.05, -1.95, 1.95)
    one.polygon([(-H, -H), (H, -H), (H, H), (-H, H)], color="ink", width=1.2)
    one.segment((-H, -H), (H, H), color="accent", width=1.2)
    one.segment((-H, H), (H, -H), color="accent", width=1.2)
    for v in (0.25, 0.5, 1, 2):
        a = math.acos(math.exp(-v))
        half = [a + (H - a) * (i / 60) ** 2 for i in range(61)]
        arc = [(x, math.acos(min(1, math.exp(v) * math.cos(x)))) for x in half]
        whole = [(x, -y) for x, y in reversed(arc)] + arc[1:]
        for s in (1, -1):
            one.path([(s * x, y) for x, y in whole], color="accent", width=0.7)
            one.path([(y, s * x) for x, y in whole], color="accent", width=0.7)
    one.polygon([(math.cos(math.pi * i / 90), math.sin(math.pi * i / 90)) for i in range(180)], color="ink", width=1,
                dash="dashed")
    one.label((H, 0), r"+\infty", pos="right", size="footnotesize")
    one.label((-H, 0), r"+\infty", pos="left", size="footnotesize")
    one.label((0, H), r"-\infty", pos="above", size="footnotesize")
    one.label((0, -H), r"-\infty", pos="below", size="footnotesize")
    t = [2 * math.pi * i / 240 for i in range(241)]
    two.axes(0, 6.9, -0.75, 0.75, xlabel=r"\theta", ylabel="u", xticks=[H, math.pi, 3 * H, 2 * math.pi],
             xticklabels=[r"\frac\pi2", r"\pi", r"\frac{3\pi}2", r"2\pi"], yticks=[-0.5, 0.5], zero="", over=0.12,
             halo=("x" + f"{math.pi:g}",))
    two.path([(a, u(math.cos(a), math.sin(a))) for a in t], color="accent", width=1.5)
    two.path([(a, math.cos(2 * a) / 2) for a in t], color="ink", width=1, dash="dotted")
