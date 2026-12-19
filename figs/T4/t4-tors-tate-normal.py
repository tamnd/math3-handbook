"""T4, Chapter 3, fig:tors-tate-normal.

The Tate normal form E(b, c) : y^2 + (1 - c)xy - by = x^3 - bx^2 with b = 4 and c = 2, that is
y^2 - xy - 4y = x^3 - 4x^2, and the seven multiples of P = (0, 0): 2P = (4, 8), 3P = (2, 2), 4P = (2, 4),
5P = (4, 0), 6P = (0, 4) and 7P = O. So P has order 7. The real curve is the set of points
y = ((x + 4) +- sqrt(g(x)))/2 with g(x) = 4x^3 - 15x^2 + 8x + 16, which has one real root near -0.75.

The method: the program computes the multiples with exact fractions by the formulas for the long Weierstrass form and
checks that 7P = O and that 2P = (b, bc) and 3P = (c, b - c).
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

A1, A2, A3 = Fr(-1), Fr(-4), Fr(-4)


def add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and y1 + y2 + A1 * x2 + A3 == 0:
        return None
    if x1 == x2:
        lam = (3 * x1 * x1 + 2 * A2 * x1 - A1 * y1) / (2 * y1 + A1 * x1 + A3)
    else:
        lam = (y2 - y1) / (x2 - x1)
    nu = y1 - lam * x1
    x3 = lam * lam + A1 * lam - A2 - x1 - x2
    return (x3, -(lam + A1) * x3 - nu - A3)


M, R = [], None
for _ in range(7):
    R = add(R, (Fr(0), Fr(0)))
    M.append(R)
assert M[6] is None
assert M[:6] == [(0, 0), (4, 8), (2, 2), (2, 4), (4, 0), (0, 4)]
B, C = 4, 2
assert M[1] == (B, B * C) and M[2] == (C, B - C)
g = lambda x: 4 * x ** 3 - 15 * x ** 2 + 8 * x + 16  # noqa: E731
lo, hi = -1.0, 0.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
X0 = hi
assert abs(X0 + 0.744) < 0.01


def pts(x1, n=400):
    xs = [X0 + (x1 - X0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    lower = [(x, ((x + 4) - math.sqrt(max(g(x), 0))) / 2) for x in xs]
    upper = [(x, ((x + 4) + math.sqrt(max(g(x), 0))) / 2) for x in xs]
    return list(reversed(lower)) + upper[1:]


ALT = ("A curve in one piece, starting at a vertical tangent near x = -0.75 and opening to the right, with two "
       "branches that rise and fall. Six marked points are labelled P at (0, 0), 2P at (4, 8), 3P at (2, 2), "
       "4P at (2, 4), 5P at (4, 0) and 6P at (0, 4).")


@figure("t4-tors-tate-normal", size=(FULL * 0.62, 3.0), alt=ALT)
def tate(c):
    c.view(-1.2, 6.2, -2.0, 10.5)
    c.axes(-1.0, 5.8, -1.6, 10.0, xticks=(2,), yticks=(8,), over=0.25)
    c.curve(pts(4.8))
    names = ["P", "2P", "3P", "4P", "5P", "6P"]
    where = ["below right", "left", "below right", "below", "above right", "above left"]
    for (x, y), nm, w in zip(M[:6], names, where):
        c.point((float(x), float(y)), nm, pos=w)
