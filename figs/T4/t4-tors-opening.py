"""T4, Chapter 3, fig:tors-opening.

Left: the real points of y^2 = x^3 + 1 and its six rational points of finite order, P = (2, 3) and its multiples
2P = (0, 1), 3P = (-1, 0), 4P = (0, -1), 5P = (2, -3) and 6P = O. Right: the real points of y^2 = x^3 - 2 and the
first multiples of P = (3, 5), whose coordinates get longer at each step: 2P = (129/100, -383/1000) and
3P = (164323/29241, -66234835/5000211).

The method: the program computes the multiples with exact fractions by the formulas of the group law and checks that
6P = O on the first curve and that every point lies on its curve.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def add(p, q, a, b):
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and y1 == -y2:
        return None
    lam = (3 * x1 * x1 + a) / (2 * y1) if (x1, y1) == (x2, y2) else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


def multiples(p, a, b, n):
    out, r = [], None
    for _ in range(n):
        r = add(r, p, a, b)
        out.append(r)
    return out


M1 = multiples((Fr(2), Fr(3)), 0, 1, 6)
assert M1[5] is None and all(y * y == x ** 3 + 1 for x, y in M1[:5])
assert M1[:5] == [(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3)]
M2 = multiples((Fr(3), Fr(5)), 0, -2, 3)
assert all(y * y == x ** 3 - 2 for x, y in M2)
assert M2[1] == (Fr(129, 100), Fr(-383, 1000)) and M2[2] == (Fr(164323, 29241), Fr(-66234835, 5000211))


def branch(g, x0, x1, n=300):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels. Left: a curve opening to the right from the point (-1, 0), with five marked points labelled P, "
       "2P, 3P, 4P and 5P at (2, 3), (0, 1), (-1, 0), (0, -1) and (2, -3). Right: a curve opening to the right from "
       "the cube root of 2, with three marked points P = (3, 5), 2P near (1.3, -0.4) and 3P near (5.6, -13.2).")


@figure("t4-tors-opening", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.view(-1.8, 3.2, -4.2, 4.2)
    a.axes(-1.6, 2.8, -4.0, 4.0, xticks=(1, 2), yticks=(-3, 3), over=0.2)
    a.curve(branch(lambda x: x ** 3 + 1, -1.0, 2.45))
    names = ["P", "2P", "3P", "4P", "5P"]
    where = ["right", "above right", "above left", "below right", "right"]
    for (x, y), nm, w in zip(M1[:5], names, where):
        a.point((float(x), float(y)), nm, pos=w)
    a.caption = "Finite order"
    c2 = 2 ** (1 / 3)
    b.view(-0.8, 7.0, -15.5, 15.5)
    b.axes(-0.5, 6.6, -15.0, 15.0, xticks=(4, 6), yticks=(-10, 10), over=0.3)
    b.curve(branch(lambda x: x ** 3 - 2, c2, 6.3))
    for (x, y), nm, w in zip(M2, ["P", "2P", "3P"], ["left", "below left", "left"]):
        b.point((float(x), float(y)), nm, pos=w)
    b.caption = "Infinite order"
