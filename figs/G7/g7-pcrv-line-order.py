"""G7, Chapter 6, fig:pcrv-line-order. Lines through the cusp of y^2 = x^3 and the orders of their zeros there.

On the line (t, ct) the polynomial y^2 - x^3 is t^2 (c^2 - t), and on the line y = 0 it is -t^3.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

SLOPES = [1.2, 0.8, -1.0]


def order(f):
    """The order of the zero at t = 0 of a polynomial in t, given by its coefficients from the constant term up."""
    return next(i for i, c in enumerate(f) if c != 0)


for m in SLOPES:
    assert order([0, 0, m * m, -1]) == 2 and abs((m**3)**2 - (m**2)**3) < 1e-9
assert order([0, 0, 0, -1]) == 3

s = np.linspace(-1.27, 1.27, 101)

ALT = ("A curve with a cusp. Three thin lines go through the cusp, and each meets the curve in one more point. The dashed "
       "horizontal line is the tangent and meets the curve only in the cusp.")


@figure("g7-pcrv-line-order", size=(FULL * 0.62, 2.5), alt=ALT)
def orders(c):
    c.view(-0.8, 2.3, -1.45, 2.0)
    for m in SLOPES:
        c.line((0, 0), (1, m), color="muted", width=0.6)
    c.line((0, 0), (1, 0), color="ink", width=0.8, dash="dashed")
    c.path(np.column_stack([s**2, s**3]), color="accent", width=style.CURVE)
    for m in SLOPES:
        c.point((m**2, m**3), color="accent")
    c.point((0, 0), color="ink")
    m = SLOPES[0]
    c.label((m**2, m**3), "(c^2, c^3)", pos="right")
    c.label((0.95, 1.14), "y = cx", pos="above left")
    c.label((2.0, 0), "y = 0", pos="above")
