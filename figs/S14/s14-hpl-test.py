"""S14, Chapter 11, fig:hpl-test. The solutions of 3x - 2y > 6: the dashed line through (2, 0) and (0, -3), the
test point (0, 0) on the wrong side, and the shaded half-plane below the line."""

from fractions import Fraction

from mhb.figlib import figure
from _s14 import dot, half_plane, plane

BOX = (-4, 5, -6, 4)
M, B = Fraction(3, 2), -3


@figure("s14-hpl-test", size=(2.6, 2.8), alt="A coordinate plane from -4 to 5 across and from -6 to 4 up. The dashed line 3x - 2y = 6 rises through (0, -3) and (2, 0). The region below and to the right of the line is shaded. A hollow dot at the origin is marked as the test point, outside the shaded region.")
def test(c):
    assert 3 * 0 - 2 * 0 <= 6
    P = plane(c, *BOX, ux=0.27, xevery=2, yevery=2)
    half_plane(c, P, M, B, BOX, above=False, strict=True, label="3x - 2y = 6", at=4.2)
    dot(c, P, (2, 0), label="(2, 0)", pos="above left", color="ink", check=(M, B))
    dot(c, P, (0, -3), label="(0, -3)", pos="right", color="ink", check=(M, B))
    dot(c, P, (0, 0), color="ink", hollow=True)
    c.text(P((-0.2, 0.2)), "test point", pos="above left", size="footnotesize")
