"""G3, Chapter 5, fig:gmap-images.

Top: the cylinder x^2 + y^2 = 1 with |z| <= 1, the paraboloid z = (x^2 + y^2)/2 and the saddle z = xy over the disc
r <= 1. Bottom: their images under the Gauss map, with the chart normals. The cylinder goes to the equator: a parallel
(series1) goes once around it, and a ruling (series2) goes to one point. The paraboloid and the saddle go into the
upper hemisphere; over the disc r <= 1 the images are the caps whose polar angle is at most atan(1). A small loop
around the vertex (series1, r = 0.5, counterclockwise from above) goes to a loop around the north pole. For the
paraboloid N = (-x, -y, 1)/|.|, and the image loop turns the same way; for the saddle N = (-y, -x, 1)/|.|, and the
image loop turns the other way.

The method: the program checks the normals against the cross products of the partial derivatives, and the turning
of the image loops by the signed area of their projections to the xy plane.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials, poly_area
from mhb.figlib import FULL, figure

VIEW = (-60, 38)
RL = 0.5                                     # the radius of the small loop


def cyl(t, z):
    return np.array([math.cos(t), math.sin(t), z])


def para(r, t):
    x, y = r * math.cos(t), r * math.sin(t)
    return np.array([x, y, (x * x + y * y) / 2])


def sadd(r, t):
    x, y = r * math.cos(t), r * math.sin(t)
    return np.array([x, y, x * y])


def n_para(p):
    n = np.array([-p[0], -p[1], 1.0])
    return n / np.linalg.norm(n)


def n_sadd(p):
    n = np.array([-p[1], -p[0], 1.0])
    return n / np.linalg.norm(n)


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


GRAPHS = [(lambda x, y: np.array([x, y, (x * x + y * y) / 2]), n_para), (lambda x, y: np.array([x, y, x * y]), n_sadd)]
for f, nf in GRAPHS:
    for x, y in [(0.3, -0.2), (0.5, 0.7), (-0.6, 0.1)]:
        xu, xv = partials(f, x, y)
        c = np.cross(xu, xv)
        assert np.allclose(c / np.linalg.norm(c), nf(f(x, y)), atol=1e-8)
TS = np.linspace(0, 2 * math.pi, 97)
assert poly_area([n_para(para(RL, t))[:2] for t in TS[:-1]]) > 0
assert poly_area([n_sadd(sadd(RL, t))[:2] for t in TS[:-1]]) < 0
ALT = ("Six panels in two rows. Top: a cylinder, a bowl and a saddle, each with a small loop drawn on it. Bottom: "
       "three spheres. The cylinder's normals all lie on the equator, drawn thick, and one vertical line of the "
       "cylinder goes to a single point. The normals of the bowl and of the saddle fill caps around the north pole; "
       "the loop on the bowl goes to a loop around the pole that turns the same way, and the loop on the saddle goes "
       "to one that turns the other way.")


def loop(s, pts, col):
    s.curve(pts, color=col, width=1.0, bias=0.1)
    for i in (76, 28):                       # near the front and near the back for the view
        s.arrow(pts[i], pts[i + 5], bias=0.12, color=col, width=1.4)


def sphere(s, cap):
    for d in range(0, 360, 30):
        s.curve([ball(math.radians(d), v) for v in np.linspace(-math.pi / 2, math.pi / 2, 25)], color="light",
                width=0.3, bias=0)
    for d in range(-60, 61, 30):
        s.curve([ball(u, math.radians(d)) for u in TS[::2]], color="light", width=0.3, bias=0)
    if cap is not None:
        s.surface(grid(ball, 0, 2 * math.pi, cap, math.pi / 2, 40, 6), color="muted", edge="muted", width=0.03,
                  k=(0.35, 0.7))


@figure("g3-gmap-images", size=(FULL, 3.4), panels=6, cols=3, share=False, view=VIEW, alt=ALT)
def images(a, b, c, d, e, f):
    s = Scene(a)
    s.surface(grid(cyl, 0, 2 * math.pi, -1, 1, 36, 6), color="muted", edge="muted", width=0.03, k=(0.45, 0.92))
    s.curve([cyl(t, 0) for t in TS], color="series1", width=1.0, bias=0.1)
    s.curve([cyl(-0.6, z) for z in np.linspace(-1, 1, 9)], color="series2", width=1.0, bias=0.1)
    s.draw()
    s = Scene(b)
    s.surface(grid(para, 0, 1, 0, 2 * math.pi, 8, 36), color="muted", edge="muted", width=0.03, k=(0.45, 0.92))
    loop(s, [para(RL, t) for t in TS], "series1")
    s.draw()
    s = Scene(c)
    s.surface(grid(sadd, 0, 1, 0, 2 * math.pi, 8, 36), color="muted", edge="muted", width=0.03, k=(0.45, 0.92))
    loop(s, [sadd(RL, t) for t in TS], "series1")
    s.draw()
    s = Scene(d)
    sphere(s, None)
    s.curve([ball(u, 0) for u in TS], color="series1", width=1.6, bias=0.1)
    s.dot(cyl(-0.6, 0), r=0.06, color="series2", bias=0.2)
    s.draw()
    cap = math.pi / 2 - math.atan(1.0)
    s = Scene(e)
    sphere(s, cap)
    loop(s, [n_para(para(RL, t)) for t in TS], "series1")
    s.draw()
    s = Scene(f)
    sphere(s, cap)
    loop(s, [n_sadd(sadd(RL, t)) for t in TS], "series1")
    s.draw()
