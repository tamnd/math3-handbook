"""N1, Chapter 9, fig:tay-order-contact. Orders of contact with the tangent y = 0 at 0.

The functions x^2, x^3 and x^4 on [-1.2, 1.2], with contact of order 1, 2 and 3 with the x-axis at 0. The
program checks the orders of contact from the derivatives at 0, computed from the coefficients.
"""

from math import factorial

from mhb.figlib import WIDE, figure, style

for p in (2, 3, 4):
    derivs = [factorial(p) if k == p else 0 for k in range(p + 1)]
    order = next(k for k, d in enumerate(derivs) if d != 0) - 1
    assert order == p - 1
assert all(x**4 < x**2 for x in (-0.9, -0.5, 0.5, 0.9))


@figure("n1-taylor-order-contact", size=(WIDE, 2.4), aspect="auto", alt="Three curves through the origin that touch the x-axis there: a parabola, a cubic that crosses the axis, and a quartic that is flatter than the parabola near the origin.")
def contact(a):
    a.axes(-1.7, 1.7, -1.4, 1.6, xticks=[-1, 1], yticks=[-1, 1])
    a.function(lambda x: x**2, -1.2, 1.2, color="ink", width=style.CURVE)
    a.function(lambda x: x**3, -1.12, 1.12, color="accent", width=style.CURVE)
    a.function(lambda x: x**4, -1.1, 1.1, color="muted", width=style.CURVE)
    a.label((-1.2, 1.44), "x^2", pos="left", size="footnotesize")
    a.label((-1.12, -(1.12**3)), "x^3", pos="left", size="footnotesize", color="accent")
    a.label((0.8, 0.8**4), "x^4", pos="below right", size="footnotesize", color="muted")
