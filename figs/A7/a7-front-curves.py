"""A7, front matter, fig:a7-curves. The real points of the curves and surfaces of the book.

Top row: the node y^2 = x^3 + x^2, the cusp y^2 = x^3, and the two axes xy = 0 in the plane. Bottom row, left: the
ideal (x^2, xy) of k[x, y], whose points are the y-axis, with a ring at the origin for the embedded prime (x, y).
Bottom row, middle: the cone xz = y^2 in space, drawn by its rulings through the vertex and two of its conics.
Bottom row, right: the twisted cubic (t, t^2, t^3) in space, with its shadow on the plane z = 0, the parabola y = x^2.

The program checks every point that it draws against the equations. The points of the node, the cusp and the cone
satisfy their equations, and the points of the twisted cubic satisfy the three 2 x 2 minors y - x^2, z - xy and
xz - y^2 of the matrix with rows (1, x, y) and (x, y, z). It also checks that the two branches of the node at the
origin have the slopes 1 and -1: its tangent cone is y^2 = x^2, the two lines y = x and y = -x.
"""

import math

from mhb.figlib import FULL, figure


def span(a, b, n=61):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


R = 1.3   # each plane picture shows the square [-R, R] x [-R, R]

NODE = [[(x, s * x * math.sqrt(x + 1)) for x in span(-1.0, 0.9)] for s in (1, -1)]
CUSP = [[(x, s * x ** 1.5) for x in span(0.0, 1.15)] for s in (1, -1)]
for branch in NODE:
    assert all(abs(y * y - x ** 3 - x * x) < 1e-12 for x, y in branch)
for branch in CUSP:
    assert all(abs(y * y - x ** 3) < 1e-12 for x, y in branch)
# The tangent cone of the node at the origin: the form of least degree of y^2 - x^3 - x^2, as a map from exponents
# (i, j) of x^i y^j to coefficients, is y^2 - x^2 = (y - x)(y + x), the two lines of slopes 1 and -1.
NODE_EQ = {(0, 2): 1, (3, 0): -1, (2, 0): -1}
LOW = min(i + j for i, j in NODE_EQ)
assert {e: a for e, a in NODE_EQ.items() if sum(e) == LOW} == {(0, 2): 1, (2, 0): -1}

# The cone xz = y^2: the line through the vertex in the direction (cos^2 t, cos t sin t, sin^2 t), and the conics
# where x + z = 1 and x + z = -1, which are ellipses about (1/2, 0, 1/2) and (-1/2, 0, -1/2).
TS = span(0.0, math.pi, 13)[:-1]
RULINGS = [[(s * math.cos(t) ** 2, s * math.cos(t) * math.sin(t), s * math.sin(t) ** 2) for s in (-1.0, 1.0)]
           for t in TS]
RIMS = [[(h * math.cos(t) ** 2, h * math.cos(t) * math.sin(t), h * math.sin(t) ** 2) for t in span(0, math.pi, 73)]
        for h in (1.0, -1.0)]
for p in [q for r in RULINGS + RIMS for q in r]:
    assert abs(p[0] * p[2] - p[1] ** 2) < 1e-12
# The twisted cubic and the three minors.
CUBIC = [(t, t * t, t ** 3) for t in span(-1.1, 1.1)]
for x, y, z in CUBIC:
    assert max(abs(y - x * x), abs(z - x * y), abs(x * z - y * y)) < 1e-12


def oblique(p):
    """A view of space: x to the right and up a little, y into the page, z up."""
    x, y, z = p
    return (x * 0.95 - y * 0.45, z + x * 0.2 + y * 0.35)


def cone_view(p):
    """The cone seen with its axis, the direction (1, 0, 1), upright: u = (x + z)/sqrt 2 up, w = (x - z)/sqrt 2
    across, and y into the page."""
    x, y, z = p
    u, w = (x + z) / math.sqrt(2), (x - z) / math.sqrt(2)
    return (w + 0.4 * y, u + 0.25 * y)


ALT = ("Six pictures of real points. Top row: the node, a curve with a loop that crosses itself at the origin; the "
       "cusp, a curve with a sharp point at the origin; and the two coordinate axes. Bottom row: the y-axis with a "
       "ring at the origin, for the ideal (x^2, xy); a double cone with its vertex at the origin, drawn by lines "
       "through the vertex and two ellipses; and the twisted cubic in space, a curve that rises from lower left to "
       "upper right, with its shadow, a parabola, drawn dashed in the plane of x and y.")

COL = "series1"
NAMES = [r"y^2 = x^3 + x^2", r"y^2 = x^3", r"xy = 0", r"(x^2, xy)", r"xz = y^2", r"(t, t^2, t^3)"]


def plane_axes(c):
    c.segment((-R, 0), (R, 0), color="muted", width=0.4)
    c.segment((0, -R), (0, R), color="muted", width=0.4)


@figure("a7-front-curves", size=(FULL, 3.3), panels=6, cols=3, alt=ALT)
def curves(node, cusp, axes, embedded, cone, cubic):
    for c, name in zip((node, cusp, axes, embedded, cone, cubic), NAMES):
        c.label((0, -R - 0.35), name, pos="center", size="footnotesize")
    plane_axes(node)
    for branch in NODE:
        node.curve(branch, color=COL)
    plane_axes(cusp)
    for branch in CUSP:
        cusp.curve(branch, color=COL)
    plane_axes(axes)
    axes.curve([(-R, 0), (R, 0)], color=COL)
    axes.curve([(0, -R), (0, R)], color=COL)
    plane_axes(embedded)
    embedded.curve([(0, -R), (0, R)], color=COL)
    embedded.circle((0, 0), 0.2, color=COL, width=0.8)
    for line in RULINGS:
        cone.segment(*[cone_view(p) for p in line], color=COL, width=0.5)
    for rim in RIMS:
        cone.curve([cone_view(p) for p in rim], color=COL, width=0.9)
    cone.point((0, 0), color=COL)
    for e, name in (((1.0, 0, 0), "x"), ((0, 1.0, 0), "y"), ((0, 0, 1.0), "z")):
        cubic.arrow(oblique((0, 0, 0)), oblique(e), color="muted", width=0.5)
        cubic.label(oblique(e), name, pos="auto", size="footnotesize", color="muted")
    cubic.curve([oblique((x, y, 0)) for x, y, _ in CUBIC], color=COL, width=0.6, dash="dashed")
    cubic.curve([oblique(p) for p in CUBIC], color=COL)
