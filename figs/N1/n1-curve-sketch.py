"""N1, Chapter 8, fig:mvt-curve-sketch. The graph of x^3 - 3x with its features.

The graph of f(x) = x^3 - 3x on [-2.1, 2.1], with f'(x) = 3(x - 1)(x + 1) and f''(x) = 6x. The zeros are 0 and
-+sqrt 3, the local maximum is (-1, 2), the local minimum is (1, -2), and the origin is an inflection point with the
tangent line y = -3x. The concave part (x < 0) is drawn in ink and the convex part (x > 0) in colour. The program
checks these features.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style


def f(x):
    return x ** 3 - 3 * x


R = sqrt(3)
assert abs(f(R)) < 1e-12 and f(0) == 0 and f(-1) == 2 and f(1) == -2
assert all(f(x) >= -3 * x for x in (0.1, 0.5, 1, 2)) and all(f(x) <= -3 * x for x in (-0.1, -0.5, -1, -2))
assert f(2.1) < 3.2 and f(-2.1) > -3.2


@figure("n1-curve-sketch", size=(WIDE, 3.0), alt="An S-shaped cubic curve that rises to a hump at (-1, 2), falls through the origin to a dip at (1, -2) and rises again. It crosses the x-axis at minus root 3, 0 and root 3. A dashed falling line touches the curve at the origin, where the bending changes; the right half of the curve is coloured.")
def curve_sketch(c):
    c.axes(-2.3, 2.3, -3.2, 3.2, xticks=[-R, -1, 1, R], xticklabels=["", "-1", "1", ""], yticks=[-2, 2])
    c.function(lambda x: -3 * x, -0.95, 0.95, color="muted", width=style.CTRL, dash="dashed")
    c.function(f, -2.1, 0, color="ink", width=style.CURVE)
    c.function(f, 0, 2.1, color="accent", width=style.CURVE)
    c.segment((-1, 0), (-1, 2), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((1, 0), (1, -2), color="muted", width=style.CONSTR, dash="dotted")
    c.point((-1, 2), "(-1, 2)", pos="above left", size="footnotesize")
    c.point((1, -2), "(1, -2)", pos="below right", size="footnotesize")
    c.point((0, 0), r=1.4)
    c.point((-R, 0), r"-\sqrt3", pos="above left", size="footnotesize")
    c.point((R, 0), r"\sqrt3", pos="below right", size="footnotesize")
    c.label((0.95, -2.85), "y = -3x", pos="right", size="footnotesize")
