"""N1, Chapter 7, fig:der-inverse-derivative. The derivative of the inverse by reflection.

The graph of x^2 on [0, 2] and of sqrt(x) on [0, 4], mirror images in the line y = x. The tangent of x^2 at
(1.5, 2.25) has the slope 3; its mirror image is the tangent of sqrt(x) at (2.25, 1.5) with the slope 1/3. The
program checks the slopes with difference quotients.
"""

from math import sqrt

from mhb.figlib import HALF, figure, style

h = 1e-6
assert abs(((1.5 + h) ** 2 - (1.5 - h) ** 2) / (2 * h) - 3) < 1e-6
assert abs((sqrt(2.25 + h) - sqrt(2.25 - h)) / (2 * h) - 1 / 3) < 1e-6


@figure("n1-inverse-derivative", size=(HALF * 1.4, 2.9), aspect="equal", alt="A parabola and the square-root curve, mirror images in a dotted diagonal line. A steep tangent touches the parabola and its mirror image, a flat tangent, touches the square-root curve.")
def inverse_derivative(c):
    c.axes(0, 4.1, 0, 4.1, xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4])
    c.segment((0, 0), (4.1, 4.1), color="muted", width=style.CONSTR, dash="dotted")
    c.function(lambda x: x * x, 0, 2.02, color="ink", width=style.CURVE)
    c.function(sqrt, 0, 4.1, n=400, color="ink", width=style.CURVE)
    c.function(lambda x: 2.25 + 3 * (x - 1.5), 0.85, 2.15, color="accent", width=style.VECTOR)
    c.function(lambda x: 1.5 + (x - 2.25) / 3, 0.3, 4.1, color="accent", width=style.VECTOR)
    c.point((1.5, 2.25), "(1.5, 2.25)", pos="left", size="footnotesize")
    c.point((2.25, 1.5), "(2.25, 1.5)", pos="below right", size="footnotesize")
    c.label((1.95, 3.8), "x^2", pos="left", size="footnotesize")
    c.label((3.9, sqrt(3.9)), r"\sqrt{x}", pos="above", size="footnotesize")
