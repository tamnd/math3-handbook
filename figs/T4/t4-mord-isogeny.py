"""T4, Chapter 4, fig:mord-isogeny.

The 2-isogeny phi from E : y^2 = x^3 - x to Ebar : y^2 = x^3 + 4x and its dual psi, on real points. The two curves
are drawn side by side, Ebar shifted 5.5 to the right. The point P = (2, sqrt 6) of E goes by phi to
phi(P) = (3/2, 5 sqrt 6/4) on Ebar, and psi takes phi(P) back to 2P = (25/24, -35 sqrt 6/288) on E. The points T = (0, 0) of E and Tbar = (0, 0) of Ebar are marked: phi sends T to Obar and psi sends Tbar to O.

The method: the program applies phi(x, y) = (y^2/x^2, y(x^2 - b)/x^2) with b = -1 and psi(x, y) = (y^2/(4x^2),
y(x^2 - bbar)/(8x^2)) with bbar = 4 in floating point, checks that phi(P) lies on Ebar, and checks that psi(phi(P))
agrees with 2P from the tangent formula on E.
"""

import math

from mhb.figlib import FULL, figure

A, B = 0, -1
AB, BB = -2 * A, A * A - 4 * B
SHIFT = 5.5
S6 = math.sqrt(6)


def phi(p):
    x, y = p
    return (y * y / (x * x), y * (x * x - B) / (x * x))


def psi(p):
    x, y = p
    return (y * y / (4 * x * x), y * (x * x - BB) / (8 * x * x))


def double(p):
    x, y = p
    lam = (3 * x * x + 2 * A * x + B) / (2 * y)
    x3 = lam * lam - A - 2 * x
    return (x3, -(y + lam * (x3 - x)))


P = (2.0, S6)
PB = phi(P)
P2 = double(P)
assert abs(PB[1] ** 2 - (PB[0] ** 3 + AB * PB[0] ** 2 + BB * PB[0])) < 1e-9
assert abs(PB[0] - 1.5) < 1e-12 and abs(PB[1] - 5 * S6 / 4) < 1e-12
assert all(abs(u - v) < 1e-12 for u, v in zip(psi(PB), P2)) and abs(P2[0] - 25 / 24) < 1e-12
assert abs(P2[1] + 35 * S6 / 288) < 1e-12


def side(f, a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(f(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval():
    xs = [-1 + (1 - math.cos(math.pi * k / 120)) / 2 for k in range(121)]
    top = [(x, math.sqrt(max(x ** 3 - x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)]


ALT = ("Two curves side by side. On the left, E has a small closed oval through the origin T and an open branch "
       "starting at x = 1; on the right, Ebar is a single branch through its origin Tbar. An arrow labelled phi runs "
       "from the point P high on the branch of E to the point phi(P) on Ebar. An arrow labelled psi arcs back over "
       "the top from phi(P) and comes down to the point 2P just below the axis, near the start of the branch of E.")


@figure("t4-mord-isogeny", size=(FULL, 2.4), aspect="auto", alt=ALT)
def isogeny(c):
    c.view(-1.6, SHIFT + 3.6, -4.6, 5.4)
    c.axes(-1.3, 2.5, -4.2, 4.2, xticks=[2], yticks=(), over=0.2, zero="")
    c.axes(SHIFT - 0.6, SHIFT + 3.0, -4.2, 4.2, xticks=[SHIFT + 1, SHIFT + 2], yticks=(), over=0.2, zero="",
           origin=(SHIFT, 0.0), xticklabels=["1", "2"])
    c.curve(oval(), closed=True)
    c.curve(side(lambda x: x ** 3 - x, 1.0, 2.45))
    c.curve([(SHIFT + x, y) for x, y in side(lambda x: x ** 3 + 4 * x, 0.0, 1.95)])
    c.label((-0.9, 3.4), "E", pos="center")
    c.label((SHIFT - 0.4, 1.6), r"\bar{E}", pos="center")
    c.point((0, 0), "T", pos="above right")
    c.point((SHIFT, 0), r"\bar{T}", pos="above left")
    c.point(P, "P", pos="left")
    c.point((SHIFT + PB[0], PB[1]), r"\phi(P)", pos="right")
    c.point(P2, "2P", pos="below left")
    c.arrow((P[0] + 0.15, P[1] + 0.1), (SHIFT + PB[0] - 0.15, PB[1] + 0.1), width=0.6, label=r"\phi", at=0.5,
            pos="above")
    c.path([(SHIFT + PB[0] - 0.05, PB[1] + 0.25), (SHIFT - 0.5, 4.8), (1.2, 4.6), (0.55, 2.0), (0.6, 0.3),
            (P2[0] - 0.12, P2[1] - 0.05)], color="ink", width=0.6, arrow="->", smooth=True)
    c.label((3.0, 4.75), r"\psi", pos="above")
