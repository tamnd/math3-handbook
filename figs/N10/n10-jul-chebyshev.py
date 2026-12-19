"""N10, Chapter 13, fig:jul-chebyshev. The map h(w) = w + 1/w of thm:jul-chebyshev.

Left, the w-plane: the unit circle (accent), the circles |w| = 1.25, 1.6 and 2.2 and eight rays from the circle.
Right, their images under h: h maps the circle |w| = r onto the ellipse with semi-axes r + 1/r and r - 1/r and foci
+-2, and the unit circle onto the segment [-2, 2] (accent), traversed twice. The program checks that h conjugates w^2
to z^2 - 2 at sample points, h(w^2) = h(w)^2 - 2.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style


def h(w):
    return w + 1 / w


for w in (1.3 + 0.4j, -2 + 1j, 0.8j + 1.1):
    assert abs(h(w * w) - (h(w) ** 2 - 2)) < 1e-12

RS = (1.25, 1.6, 2.2)
ANGLES = [k * math.pi / 4 + math.pi / 8 for k in range(8)]


def circle_pts(r, n=120):
    return [r * cmath.exp(2j * math.pi * k / n) for k in range(n)]


def ray_pts(t, n=40):
    return [(1 + 1.2 * k / n) * cmath.exp(1j * t) for k in range(n + 1)]


def xy(zs, f=lambda z: z):
    return [(f(z).real, f(z).imag) for z in zs]


ALT = ("Two panels. Left: the unit circle in accent, three larger circles about it and eight rays from it. Right: "
       "the segment from -2 to 2 in accent, three ellipses around it with foci at -2 and 2, and eight curves running "
       "out from the segment.")


@figure("n10-jul-chebyshev", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def chebyshev(left, right):
    for c, f, lim in ((left, lambda z: z, 2.5), (right, h, 2.9)):
        c.view(-lim, lim, -2.3, 2.3)
        c.line((-lim, 0), (lim, 0), color="muted", width=style.AXIS)
        c.line((0, -2.3), (0, 2.3), color="muted", width=style.AXIS)
        for r in RS:
            c.path(xy(circle_pts(r), f), color="ink", closed=True, width=style.CTRL)
        for t in ANGLES:
            c.path(xy(ray_pts(t), f), color="muted", width=style.CTRL)
    left.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    right.path([(-2, 0), (2, 0)], color="accent", width=style.CURVE)
    for x in (-2, 2):
        right.point((x, 0), color="accent")
    left.caption = "$w$"
    right.caption = "$z = w + 1/w$"
