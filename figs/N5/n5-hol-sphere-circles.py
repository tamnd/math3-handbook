"""N5, Chapter 1, fig:hol-sphere-circles.

The unit sphere above the plane z = 0, which carries the complex plane, seen from the side. Stereographic projection
from the north pole N = (0, 0, 1) sends the point x + iy to (2x, 2y, x^2 + y^2 - 1)/(x^2 + y^2 + 1). The line x = 1/2
goes to a circle through N: it lies on the plane X + Z/2 = 1/2 through N and the line. The circle |z - 3/2| = 1/2,
which does not pass through 0 or N, goes to a circle on the sphere that misses N.

The method: the program maps samples of the two curves, checks that the images lie on the sphere, that the image of
the line lies on the plane X + Z/2 = 1/2, and that the image of the circle lies on one plane too (the 3 x 3
determinants of differences of four sample images vanish). Parts of the curves behind the sphere are dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

AZ, EL = -60.0, 18.0
CAM = Camera(AZ, EL)


def sphere(z):
    d = abs(z) ** 2 + 1
    return np.array([2 * z.real / d, 2 * z.imag / d, (abs(z) ** 2 - 1) / d])


LINE = [complex(0.5, math.tan(math.pi * (k / 400 - 0.5) * 0.999)) for k in range(401)]
CIRC = [1.5 + 0.5 * complex(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)]
LI = [sphere(z) for z in LINE]
CI = [sphere(z) for z in CIRC]
for p in LI + CI:
    assert abs(p @ p - 1) < 1e-12
for p in LI:
    assert abs(p[0] + p[2] / 2 - 0.5) < 1e-12
for k in range(0, 240, 17):
    q = [CI[k], CI[(k + 60) % 240], CI[(k + 130) % 240], CI[(k + 200) % 240]]
    assert abs(np.linalg.det(np.array([q[1] - q[0], q[2] - q[0], q[3] - q[0]]))) < 1e-12
ALT = ("A sphere seen from the side, resting with its center on a horizontal plane drawn as a parallelogram. In the "
       "plane lie a straight line and a small circle. On the sphere, the image of the line is a circle through the top "
       "point N, and the image of the small circle is a smaller circle on the upper part of the sphere.")


def visible(p):
    return float(np.asarray(p) @ CAM.eye) >= 0


def draw(c, pts, color, front_only=False):
    run, vis = [], None
    for p in pts:
        v = visible(p)
        if vis is not None and v != vis:
            if len(run) > 1 and (vis or not front_only):
                c.path(run, color=color, width=0.8, dash="solid" if vis else "dashed")
            run = [run[-1]]
        run.append(p)
        vis = v
    if len(run) > 1 and (vis or not front_only):
        c.path(run, color=color, width=0.8, dash="solid" if vis else "dashed")


@figure("n5-hol-sphere-circles", size=(FULL * 0.6, 2.4), view=(AZ, EL), alt=ALT)
def circles(c):
    s = 2.4
    c.path([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], color="muted", width=0.5, closed=True)
    e = CAM.eye
    rim = [np.cos(t) * CAM.right + np.sin(t) * CAM.up for t in np.linspace(0, 2 * math.pi, 181)]
    c.path(rim, color="ink", width=0.6)
    draw(c, [np.array([math.cos(t), math.sin(t), 0]) for t in np.linspace(0, 2 * math.pi, 181)], "muted")
    c.path([(0.5, -s, 0), (0.5, s, 0)], color="accent", width=0.8)
    c.path([(z.real, z.imag, 0) for z in CIRC], color="ink", width=0.8)
    draw(c, LI, "accent")
    draw(c, CI, "ink")
    c.point((0, 0, 1), label="N", pos="above")
    c.label((0.5, s, 0), "x = 1/2", pos="right", size="scriptsize", color="accent", halo=True)  # on the plane edge
    assert e[2] > 0
