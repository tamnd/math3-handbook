"""G7, Chapter 2, fig:pvar-pieces. The curve x^2 = yz in the three standard affine pieces of the plane.

The program computes the coordinates of P = [1 : 1 : 1] and Q = [2 : 4 : 1] in each piece with exact fractions and
checks that they satisfy the equation of the piece.
"""

from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure

POINTS = {"P": (1, 1, 1), "Q": (2, 4, 1)}


def piece(p, i):
    """The two coordinates of the point in the piece where coordinate i is 1."""
    return tuple(F(c, p[i]) for j, c in enumerate(p) if j != i)


assert all(x * x == y * z for x, y, z in POINTS.values())
IN = {n: [piece(p, i) for i in (2, 1, 0)] for n, p in POINTS.items()}
assert IN["Q"] == [(2, 4), (F(1, 2), F(1, 4)), (2, F(1, 2))]
for a, b, c in IN.values():
    assert a[1] == a[0] ** 2 and b[1] == b[0] ** 2 and c[0] * c[1] == 1

ALT = ("Three pictures of one curve. Left, the piece z = 1: the parabola y = x^2 with P at (1, 1) and Q at (2, 4). "
       "Middle, the piece y = 1: the parabola z = x^2 with P at (1, 1) and Q at (1/2, 1/4), nearer to the origin. "
       "Right, the piece x = 1: the hyperbola yz = 1 with P at (1, 1) and Q at (2, 1/2).")


@figure("g7-pvar-pieces", size=(FULL, 2.0), panels=3, aspect="auto", share=False, alt=ALT)
def pieces(cs):
    a, b, c = cs
    a.axes(-2.4, 2.6, -1.2, 5.2, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[4], zero="")
    b.axes(-1.6, 1.7, -0.6, 2.6, xlabel="x", ylabel="z", xticks=[-1, 1], yticks=[2], zero="", over=0.15)
    c.axes(-3.1, 3.3, -3.1, 3.3, xlabel="y", ylabel="z", xticks=[2], yticks=[2], zero="")
    a.function(lambda x: x * x, -2.28, 2.28, color="accent")
    b.function(lambda x: x * x, -1.6, 1.6, color="accent")
    for s in (1, -1):
        c.curve([(s * u, s / u) for u in np.geomspace(0.32, 3.1, 120)], color="accent")
    for name, place in (("P", ("right", "right", "above right")), ("Q", ("right", "right", "above right"))):
        for cv, p, pos in zip(cs, IN[name], place):
            cv.point(tuple(map(float, p)), name, pos=pos)
    for cv, words, x, y in ((a, "z = 1", 0, -1.2), (b, "y = 1", 0, -0.6), (c, "x = 1", 0, -3.1)):
        cv.label((x, y), words, pos="below", gap=5)
