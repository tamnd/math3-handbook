"""T4, Chapter 9, fig:isog-opening.

The 2-isogeny phi(x, y) = (x - 1/x, y(1 + 1/x^2)) from E : y^2 = x^3 - x to E' : y^2 = x^3 + 4x, on real points,
E on the left and E' shifted 5.5 to the right. The kernel is {O, T} with T = (0, 0). The point P = (2, sqrt 6) on
the branch of E and P + T = (-1/2, sqrt 6/4) on the oval both go to phi(P) = (3/2, 5 sqrt 6/4); T goes to O'.

The method: the program checks that P and P + T lie on E, that P + T is the third point of the chord through P and
T reflected, and that both images agree and lie on E'.
"""

import math

from mhb.figlib import FULL, figure

SHIFT = 5.5
S6 = math.sqrt(6)


def phi(p):
    x, y = p
    return (x - 1 / x, y * (1 + 1 / (x * x)))


P = (2.0, S6)
PT = (-0.5, S6 / 4)
for x, y in (P, PT):
    assert abs(y * y - (x ** 3 - x)) < 1e-12
# chord through P and T = (0, 0): slope y/x, third point x3 = m^2 - x, then reflect
m = P[1] / P[0]
x3 = m * m - P[0]
assert abs(x3 - PT[0]) < 1e-12 and abs(m * x3 + PT[1]) < 1e-12
Q1, Q2 = phi(P), phi(PT)
assert all(abs(u - v) < 1e-12 for u, v in zip(Q1, Q2))
assert abs(Q1[0] - 1.5) < 1e-12 and abs(Q1[1] - 5 * S6 / 4) < 1e-12
assert abs(Q1[1] ** 2 - (Q1[0] ** 3 + 4 * Q1[0])) < 1e-9


def side(f, a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(f(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval():
    xs = [-1 + (1 - math.cos(math.pi * k / 120)) / 2 for k in range(121)]
    top = [(x, math.sqrt(max(x ** 3 - x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)]


ALT = ("Two curves side by side. On the left, E has a closed oval through the origin T and a branch starting at "
       "x = 1. On the right, E' is one branch through its origin. The point P high on the branch of E and the point "
       "P + T on the oval each send an arrow labelled phi to the same point phi(P) of E'; the arrow from P + T "
       "arcs over the top. A dashed arrow from T points down and off the picture, labelled phi(T) = O'.")


@figure("t4-isog-opening", size=(FULL, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.view(-1.6, SHIFT + 3.6, -4.6, 5.4)
    c.axes(-1.3, 2.5, -4.2, 4.2, xticks=[1, 2], yticks=(), over=0.2, zero="")
    c.axes(SHIFT - 0.6, SHIFT + 3.0, -4.2, 4.2, xticks=[SHIFT + 1, SHIFT + 2], yticks=(), over=0.2, zero="",
           origin=(SHIFT, 0.0), xticklabels=["1", "2"])
    c.curve(oval(), closed=True, color="series2")
    c.curve(side(lambda x: x ** 3 - x, 1.0, 2.45), color="series1")
    c.curve([(SHIFT + x, y) for x, y in side(lambda x: x ** 3 + 4 * x, 0.0, 1.95)], color="ink")
    c.label((-0.9, 3.4), "E", pos="center")
    c.label((SHIFT - 0.5, -2.6), r"E'", pos="center")
    c.point((0, 0), "T", pos="below right")
    c.point(P, "P", pos="left")
    c.point(PT, "P + T", pos="above left")
    c.point((SHIFT + Q1[0], Q1[1]), r"\phi(P)", pos="right")
    c.arrow((P[0] + 0.15, P[1] + 0.1), (SHIFT + Q1[0] - 0.15, Q1[1] + 0.05), width=0.6, label=r"\phi", at=0.5,
            pos="above")
    c.path([(PT[0] - 0.05, PT[1] + 0.2), (-0.45, 3.2), (1.4, 4.95), (4.6, 4.9), (SHIFT + Q1[0] - 0.05, Q1[1] + 0.25)],
           color="ink", width=0.6, arrow="->", smooth=True)
    c.label((3.0, 4.95), r"\phi", pos="above")
    c.arrow((0.06, -0.25), (0.45, -4.4), width=0.5, dash="dashed", label=r"\phi(T) = O'", at=1.0, pos="right")
