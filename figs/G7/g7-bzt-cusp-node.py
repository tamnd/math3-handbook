"""G7, Chapter 7, fig:bzt-cusp-node. The cusp y^2 z = x^3 and the node y^2 z = x^3 + x^2 z in the parts z = 1 and y = 1.

The number at the origin is an order along the cusp. The cusp is (t^2, t^3) in the part z = 1 and (t, t^3) in the
part y = 1. The substitution into the equation of the node gives -t^4 and -t^5.
"""

import numpy as np
from numpy.polynomial import Polynomial as P

from mhb.figlib import FULL, figure, style

T = P([0, 1])
order = lambda p: int(np.flatnonzero(p.coef)[0])
FOUR = order((T**3)**2 - (T**2)**3 - (T**2)**2)
FIVE = order(T**3 - T**3 - T**2 * T**3)
assert (FOUR, FIVE) == (4, 5) and FOUR + FIVE == 3 * 3

ALT = ("Two pictures. Left, in the coordinates x and y, a curve with a cusp at the origin and a dashed curve that crosses "
       "itself there; the origin has the number 4. Right, in the coordinates x and z, two curves that rise through the "
       "origin with the same horizontal tangent, one of them dashed; the origin has the number 5.")


@figure("g7-bzt-cusp-node", size=(FULL * 0.9, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def parts(left, right):
    left.axes(-1.5, 1.7, -1.9, 1.9, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.12)
    right.axes(-1.5, 1.5, -1.9, 1.9, xlabel="x", ylabel="z", xticks=(), yticks=(), zero="", over=0.12)
    s = np.linspace(-1.5, 1.5, 121)
    node = np.column_stack([s**2 - 1, s * (s**2 - 1)])
    t = np.linspace(-1.235, 1.235, 101)
    cusp = np.column_stack([t**2, t**3])
    assert np.allclose(node[:, 1]**2, node[:, 0]**3 + node[:, 0]**2) and np.allclose(cusp[:, 1]**2, cusp[:, 0]**3)
    left.path(cusp, color="accent", width=style.CURVE)
    left.path(node, color="ink", width=0.9, dash="dashed")
    x = np.linspace(-0.82, 0.82, 101)
    z = x**3 / (1 - x**2)
    assert np.allclose(z, x**3 + x**2 * z) and abs(z).max() < 1.9
    # the other two branches of the node, |x| > 1, have |z| >= 3 sqrt(3)/2 and lie outside the picture
    far = np.linspace(1.001, 9, 5000)
    assert abs(far**3 / (1 - far**2)).min() > 2.59
    right.path(np.column_stack([t, t**3]), color="accent", width=style.CURVE)
    right.path(np.column_stack([x, z]), color="ink", width=0.9, dash="dashed")
    for c, n in ((left, FOUR), (right, FIVE)):
        c.point((0, 0), color="ink", r=2.0)
    left.label((0, 0), str(FOUR), pos=112, gap=9)
    right.label((0, 0), str(FIVE), pos="below right", gap=5)
    left.caption, right.caption = "$z = 1$", "$y = 1$"
