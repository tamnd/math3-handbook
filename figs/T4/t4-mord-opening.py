"""T4, Chapter 4, fig:mord-opening.

The multiples nP of P = (0, 0) on y^2 + y = x^3 - x for n = 1, ..., 12, each marked with its number n on the real
curve. Left: the window [-1.3, 2.3] x [-3.6, 2.6] near the origin, which holds the ten points other than 6P and 10P,
on the oval and on the branch. Right: a wider window that also holds 6P = (6, 14) and 10P = (161/16, -2065/64).

The method: the program computes the multiples with exact fractions by the chord and tangent formulas, checks that each
lies on the curve, and checks which of them fall in the left window.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def add(p, q):
    """The sum on y^2 + y = x^3 - x; None is O."""
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2:
        if y1 + y2 + 1 == 0:
            return None
        lam = (3 * x1 * x1 - 1) / (2 * y1 + 1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, -lam * x3 - (y1 - lam * x1) - 1)


MULT, Q = {}, None
for n in range(1, 13):
    Q = add(Q, (Fr(0), Fr(0)))
    MULT[n] = Q
    assert Q[1] ** 2 + Q[1] == Q[0] ** 3 - Q[0]
assert MULT[6] == (6, 14) and MULT[10] == (Fr(161, 16), Fr(-2065, 64))
NEAR = [n for n, (x, y) in MULT.items() if -1.3 <= x <= 2.3 and -3.6 <= y <= 2.6]
assert NEAR == [1, 2, 3, 4, 5, 7, 8, 9, 11, 12]


def disc(x):
    return 1 + 4 * (x ** 3 - x)


def root(lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        if (disc(lo) > 0) == (disc(mid) > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


R1, R2, R3 = root(-1.2, -1.0), root(0.2, 0.3), root(0.8, 0.9)


def piece(a, b, n=240):
    """The closed path of the curve over [a, b] between two roots of disc, or from the root a out to b."""
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    up = [(x, (-1 + math.sqrt(max(disc(x), 0))) / 2) for x in xs]
    down = [(x, (-1 - math.sqrt(max(disc(x), 0))) / 2) for x in xs]
    return up, down


def branch(b, n=300):
    xs = [R3 + (b - R3) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    up = [(x, (-1 + math.sqrt(max(disc(x), 0))) / 2) for x in xs]
    down = [(x, (-1 - math.sqrt(max(disc(x), 0))) / 2) for x in xs]
    return list(reversed(down)) + up[1:]


OVAL = piece(R1, R2)
OVAL = OVAL[0] + list(reversed(OVAL[1]))

ALT = ("Two panels of the same cubic curve, which has a closed oval on the left and an open branch on the right. On "
       "the left, a close view near the origin with ten dots numbered 1, 2, 3, 4, 5, 7, 8, 9, 11 and 12, spread over "
       "the oval and the branch. On the right, a wider view with all twelve dots; the dots 6, at the top, and 10, at "
       "the bottom right, lie far out on the branch.")

POS = {1: "above right", 2: "right", 3: "below left", 4: "right", 5: "below right", 7: "above left", 8: "right",
       9: "below", 11: "right", 12: "left"}


@figure("t4-mord-opening", size=(FULL, 2.8), panels=2, share=False, aspect="auto", ratios=(1, 1.25), alt=ALT)
def opening(a, b):
    a.view(-1.5, 2.6, -3.9, 2.9)
    a.axes(-1.3, 2.3, -3.6, 2.6, xticks=[2], yticks=[-2, 2], over=0.2, zero="")
    a.curve(OVAL, closed=True)
    a.curve(branch(2.3))
    for n in NEAR:
        a.point((float(MULT[n][0]), float(MULT[n][1])), str(n), pos=POS[n])
    a.caption = "Near the origin"
    b.view(-2.5, 12.5, -36, 18)
    b.axes(-2, 11.5, -34, 16, xticks=[5, 10], yticks=[-30, -20, -10, 10], over=0.4, zero="")
    b.curve(OVAL, closed=True)
    b.curve(branch(10.6))
    for n in NEAR:
        b.point((float(MULT[n][0]), float(MULT[n][1])), r=1.3)
    b.point((6, 14), "6P", pos="left")
    b.point((161 / 16, -2065 / 64), "10P", pos="left")
    b.caption = "A wider view"
