"""G13, Chapter 10, fig:smo-adjunction. A curve Y on a surface X with a tangent and a normal vector.

The surface has the coordinates u and v, the curve is f = 0 with f = v, and the picture is the map `at`.
"""

import math

from mhb.figlib import figure, tint


def at(u, v):
    return 2.6 * u + 0.7 * v, 0.55 * math.sin(1.7 * u) + 1.5 * v


def along(du, dv, e=1e-5):                           # the image of the vector (du, dv) at the point (0.15, 0)
    (x0, y0), (x1, y1) = at(0.15 - e * du, -e * dv), at(0.15 + e * du, e * dv)
    return (x1 - x0) / (2 * e), (y1 - y0) / (2 * e)


US = [i / 30 for i in range(-30, 31)]
TANGENT, NORMAL = along(1, 0), along(0, 1)
assert abs(TANGENT[0] * NORMAL[1] - TANGENT[1] * NORMAL[0]) > 1            # the two vectors are a basis
ALT = ("A curved patch, the surface X, with a curve Y through its middle. Thin curves at both sides are the curves where f is another "
       "constant. At a point of Y one arrow goes along the curve, with the label df = 0. Another arrow goes across the thin "
       "curves, with the label df is not 0.")


@figure("g13-smo-adjunction", size=(4.0, 2.4), alt=ALT)
def adjunction(c):
    edge = [at(u, -1) for u in US] + [at(u, 1) for u in reversed(US)]
    c.path(edge, color="muted", width=0.7, closed=True, fill=tint("accent", 0.9), layer=0)
    for v in (-0.4, 0.4):
        c.path([at(u, v) for u in US], color="light", width=0.7, layer=0)
    c.curve([at(u, 0) for u in US], color="accent")
    x, y = at(0.15, 0)
    c.arrow((x, y), (x + 0.36 * TANGENT[0], y + 0.36 * TANGENT[1]), width=1.2)
    c.arrow((x, y), (x + 0.62 * NORMAL[0], y + 0.62 * NORMAL[1]), width=1.2)
    c.point((x, y), color="ink", r=2.2)
    c.label((1.47, 0.15), "df = 0", pos="center", size="footnotesize")
    c.label((0.25, 0.97), r"df \neq 0", pos="center", size="footnotesize")
    c.label(at(-1, 0), "Y", pos="left", gap=4, color="accent")
    c.label(at(1, 1), "X", pos="right", gap=4)
