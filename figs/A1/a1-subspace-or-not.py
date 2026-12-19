"""A1, Chapter 4, fig:subspace-or-not. Four sets in the plane, one subspace and three sets that fail a rule.

(a) The line y = x/2 through 0: sums and multiples of its points stay on it. (b) The line y = x/2 + 1 misses 0,
and the sum of two of its points leaves it. (c) The union of the two axes: u on one axis, v on the other, u + v
on neither. (d) The quarter plane x >= 0, y >= 0: v is in it and -v is not. The method: the program checks each
claim with the equation of the set before it draws the points.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

BOX = (-2.2, 2.2, -1.6, 2.2)


def on_line(p, c):
    return abs(p[1] - (p[0] / 2 + c)) < 1e-12


def in_axes(p):
    return abs(p[0]) < 1e-12 or abs(p[1]) < 1e-12


def in_quarter(p):
    return p[0] >= 0 and p[1] >= 0


UA, VA = np.array([-1.6, -0.8]), np.array([1.0, 0.5])
UB, VB = np.array([-1.6, 0.2]), np.array([0.8, 1.4])
UC, VC = np.array([1.4, 0.0]), np.array([0.0, 1.2])
VD = np.array([1.2, 0.8])
assert on_line(UA, 0) and on_line(VA, 0) and on_line(UA + VA, 0) and on_line(2 * VA, 0)
assert on_line(UB, 1) and on_line(VB, 1) and not on_line(UB + VB, 1) and not on_line((0, 0), 1)
assert in_axes(UC) and in_axes(VC) and not in_axes(UC + VC)
assert in_quarter(VD) and not in_quarter(-VD)

ALT = ("Four small pictures of the plane. A line through the origin with two points and their sum on it. "
       "A line that misses the origin, with two of its points whose sum lies off it. "
       "The two axes, with one point on each and their sum off both. "
       "The quarter plane, with a vector in it and its negative outside.")


def frame(c):
    x0, x1, y0, y1 = BOX
    c.view(x0, x1, y0, y1)
    c.segment((x0, 0), (x1, 0), color="muted", width=style.AXIS)
    c.segment((0, y0), (0, y1), color="muted", width=style.AXIS)


@figure("a1-subspace-or-not", size=(FULL, 1.75), panels=4, alt=ALT)
def subspace_or_not(a, b, c, d):
    frame(a)
    a.segment((-2.2, -1.1), (2.2, 1.1), color="accent", width=style.CURVE)
    a.arrow((0, 0), UA, label=r"\mathbf{u}", pos="above left")
    a.arrow((0, 0), VA, label=r"\mathbf{v}", pos="below right")
    a.point(UA + VA, r"\mathbf{u}+\mathbf{v}", pos="below right", color="accent")
    a.caption = "a subspace"

    frame(b)
    b.segment((-2.2, -0.1), (1.4, 1.7), color="accent", width=style.CURVE)
    b.arrow((0, 0), UB, label=r"\mathbf{u}", pos="above left")
    b.arrow((0, 0), VB, label=r"\mathbf{v}", pos="below right")
    b.point(UB + VB, r"\mathbf{u}+\mathbf{v}", pos="above", color="ink", hollow=True)
    b.point((0, 0), color="ink", hollow=True)
    b.caption = "misses 0"

    c.view(*BOX)
    c.segment((-2.2, 0), (2.2, 0), color="accent", width=style.CURVE)
    c.segment((0, -1.6), (0, 2.2), color="accent", width=style.CURVE)
    c.arrow((0, 0), UC, label=r"\mathbf{u}", pos="below")
    c.arrow((0, 0), VC, label=r"\mathbf{v}", pos="left")
    c.point(UC + VC, r"\mathbf{u}+\mathbf{v}", pos="above", hollow=True)
    c.caption = "two axes"

    frame(d)
    d.region([(0, 0), (2.2, 0), (2.2, 2.2), (0, 2.2)], color="accent")
    d.arrow((0, 0), VD, label=r"\mathbf{v}", pos="above")
    d.arrow((0, 0), -VD, label=r"-\mathbf{v}", pos="below", color="muted")
    d.caption = "a quarter plane"
