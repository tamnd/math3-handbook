"""G9, Chapter 5, fig:tubn-collar. A surface with two boundary circles and a collar.

The surface is x^2 + y^2 = r(z)^2 with r(z) = 0.62 + 0.16 cos(3 z), 0 <= z <= 2.4. The collar of the lower circle has the height
s = z, the collar of the upper circle the height s = 2.4 - z, and the field that points inward has the flow lines on the
meridians. The program checks that the field is tangent to the surface and points inward.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU, TOP, DEEP = 2 * math.pi, 2.4, 0.62


def radius(z):
    return 0.62 + 0.16 * math.cos(3 * z)


def surface(u, z):
    return np.array([radius(z) * math.cos(u), radius(z) * math.sin(u), z])


for z, sign in ((0.0, 1), (TOP, -1)):
    v = sign * (surface(0.7, z + 1e-5) - surface(0.7, z - 1e-5)) / 2e-5
    p = surface(0.7, z)
    grad = np.array([2 * p[0], 2 * p[1], 2 * radius(z) * 0.48 * math.sin(3 * z)])
    assert abs(grad @ v) < 1e-6 and sign * v[2] > 0

ALT = ("A surface like a vase without a bottom, open above and below. Its two boundary circles are drawn thick. Short arrows on "
       "the surface start at the two circles and go inward, and two thin closed curves run beside each boundary circle.")


@figure("g9-tubn-collar", size=(FULL * 0.5, 2.7), panels=1, alt=ALT)
def collar(ax):
    ax.camera = cam = Camera(-90, 22)
    light = cam.eye + 0.6 * cam.up - 0.6 * cam.right
    light /= np.linalg.norm(light)
    us, zs = np.linspace(0, TAU, 49), np.linspace(0, TOP, 21)
    items = []
    for z0, z1 in zip(zs[:-1], zs[1:]):
        for u0, u1 in zip(us[:-1], us[1:]):
            q = np.array([surface(u0, z0), surface(u1, z0), surface(u1, z1), surface(u0, z1)])
            n = np.cross(q[2] - q[0], q[3] - q[1])
            n /= np.linalg.norm(n)
            if n @ cam.eye < 0 and z1 < 1.4:                    # hidden behind the front
                continue
            colour = "series2" if n @ cam.eye > 0 else "muted"
            items.append((cam.depth(q.mean(axis=0)), q, tint(colour, 0.9 - 0.3 * abs(float(n @ light))), None))
    fine = np.linspace(0, TAU, 73)
    for z, colour, width in ((0, "ink", 1.5), (TOP, "ink", 1.5), (0.3, "series1", 0.7), (0.6, "series1", 0.7),
                             (TOP - 0.3, "series1", 0.7), (TOP - 0.6, "series1", 0.7)):
        for u0, u1 in zip(fine[:-1], fine[1:]):
            q = np.array([surface(u0, z), surface(u1, z)])
            if q.mean(axis=0)[:2] @ cam.eye[:2] < -0.1 and z < 1.4:
                continue
            items.append((cam.depth(q.mean(axis=0)) + 0.12, q, colour, width))
    for _, q, colour, width in sorted(items, key=lambda it: it[0]):
        if width is None:
            ax.path(q, color=colour, width=0.2, closed=True, fill=colour)
        else:
            ax.path(q, color=colour, width=width)
    for u in np.radians(np.arange(-168, 0, 26)):
        for z, sign in ((0.0, 1), (TOP, -1)):
            line = [surface(u, z + sign * s) for s in np.linspace(0, DEEP + 0.15, 9)]
            ax.path(line, color="series1", width=1.0, arrow="->")
