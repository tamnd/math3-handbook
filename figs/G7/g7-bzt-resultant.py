"""G7, Chapter 7, fig:bzt-resultant. Two ellipses and the graph of their resultant R = 9(5x^2 - 4)^2.

The program computes the 4 x 4 determinant of the resultant with respect to y at many places x.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def resultant(x):
    p, q = x * x - 4, 4 * x * x - 4
    return np.linalg.det([[4, 0, p, 0], [0, 4, 0, p], [1, 0, q, 0], [0, 1, 0, q]])


R = lambda x: 9 * (5 * x * x - 4) ** 2
for v in np.linspace(-3, 3, 25):
    assert np.isclose(resultant(v), R(v))
A = 2 / 5**0.5
assert abs(R(A)) < 1e-12 and R(0) == 144
for sx in (A, -A):
    for sy in (A, -A):
        assert abs(sx**2 + 4 * sy**2 - 4) < 1e-12 and abs(4 * sx**2 + sy**2 - 4) < 1e-12

BASE, UNIT = -4.0, 1.3 / 144   # the axis of the graph and its scale
ALT = ("Above, a wide and a tall ellipse that cross in four marked points. Dashed vertical lines go from the points down to "
       "a horizontal axis. There the graph of the resultant touches the axis in two points, one below each pair, with a "
       "hump of height 144 between them.")


@figure("g7-bzt-resultant", size=(FULL * 0.62, 3.4), alt=ALT)
def res(c):
    c.view(-2.6, 2.9, -4.5, 2.25)
    a = np.linspace(0, 2 * np.pi, 145)
    for s in (A, -A):
        c.segment((s, A), (s, BASE), color="muted", width=style.CTRL, dash="dashed")
    c.path(np.column_stack([2 * np.cos(a), np.sin(a)]), color="accent", width=style.CURVE, closed=True)
    c.path(np.column_stack([np.cos(a), 2 * np.sin(a)]), color="accent", width=style.CURVE, closed=True)
    c.arrow((-2.4, BASE), (2.5, BASE), width=style.AXIS)
    c.label((2.5, BASE), "x", pos="right")
    x = np.linspace(-1.29, 1.29, 121)
    c.path(np.column_stack([x, BASE + UNIT * R(x)]), color="ink", width=0.9)
    c.label((1.27, BASE + UNIT * R(1.27)), "R(x, 1)", pos="right", size="footnotesize", gap=4)
    c.label((0, BASE + UNIT * 144), "144", pos="above", size="footnotesize")
    for s in (A, -A):
        c.point((s, BASE), color="ink")
        for y in (A, -A):
            c.point((s, y), color="ink")
    c.label((A, BASE), r"\tfrac{2}{\sqrt5}", pos="below", size="footnotesize", gap=3)
    c.label((-A, BASE), r"-\tfrac{2}{\sqrt5}", pos="below", size="footnotesize", gap=3)
