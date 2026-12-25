"""G7, Chapter 6, fig:pcrv-real-node. The nodes of y^2 = x^3 + x^2 and y^2 = x^3 - x^2 in the real plane.

The lowest parts are y^2 - x^2, with two real factors, and y^2 + x^2, with none.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

t = np.linspace(-1.5, 1.5, 121)
u = np.linspace(-0.8, 0.8, 81)
A = np.column_stack([t**2 - 1, t * (t**2 - 1)])
B = np.column_stack([1 + u**2, u * (1 + u**2)])
assert np.allclose(A[:, 1]**2, A[:, 0]**3 + A[:, 0]**2)
assert np.allclose(B[:, 1]**2, B[:, 0]**3 - B[:, 0]**2) and B[:, 0].min() >= 1

ALT = ("On the left a curve crosses itself in the origin, and two dashed lines are its tangents there. On the right the "
       "origin is an isolated point, and the rest of the curve lies to the right of it.")


@figure("g7-pcrv-real-node", size=(FULL * 0.8, 2.0), panels=2, alt=ALT)
def nodes(a, b):
    a.view(-1.35, 1.35, -1.2, 1.2)
    b.view(-0.8, 1.9, -1.2, 1.2)
    for m in (1, -1):
        a.line((0, 0), (1, m), color="ink", width=0.8, dash="dashed")
    a.path(A, color="accent", width=style.CURVE)
    b.path(B, color="accent", width=style.CURVE)
    for c, name in ((a, "y^2 = x^3 + x^2"), (b, "y^2 = x^3 - x^2")):
        c.point((0, 0), color="accent", r=2.0)
        c.caption = f"${name}$"
