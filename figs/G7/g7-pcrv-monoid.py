"""G7, Chapter 6, fig:pcrv-monoid. The quartic x^4 + y^4 = xy(x + y) and lines through its triple point.

The line y = tx meets the curve in the origin and in the point with x = t(1 + t)/(1 + t^4).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

SLOPES = [0.35, 1.0, 2.2, -0.42]


def point(c, s):
    """The further point on the line with the direction (c, s): t = s/c, written without a division by c."""
    r = c * s * (c + s) / (c**4 + s**4)
    return r * c, r * s


th = np.linspace(0, np.pi, 301)
x, y = point(np.cos(th), np.sin(th))
assert np.allclose(x**4 + y**4, x * y * (x + y))
for m in SLOPES:
    a, b = point(1, m)
    assert np.isclose(a, m * (1 + m) / (1 + m**4)) and np.isclose(b, m * a)

ALT = ("A curve with one large loop and two small loops that meet in the origin. Four thin lines go through the origin, and "
       "each meets the curve in one further marked point.")


@figure("g7-pcrv-monoid", size=(FULL * 0.6, 2.6), alt=ALT)
def monoid(c):
    c.view(-0.75, 1.5, -0.7, 1.3)
    for m in SLOPES:
        c.line((0, 0), (1, m), color="muted", width=0.6)
    c.path(np.column_stack([x, y]), color="accent", width=style.CURVE)
    for m in SLOPES:
        c.point(point(1, m), color="accent")
    c.point((0, 0), color="ink")
