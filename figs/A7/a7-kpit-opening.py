"""A7, Chapter 7, fig:kpit-opening. The twisted cubic in the chart w = 1 and two quadrics through it.

In the chart w = 1 the twisted cubic is the curve (t^3, t^2, t). It lies on the cone xz = y^2 and on the parabolic
cylinder y = z^2 (the quadric yw = z^2). These two surfaces meet in the cubic and in the line y = z = 0: on the
cylinder, xz - y^2 = z(x - z^3). The program checks that the cubic lies on both surfaces, that the cone is
parametrized correctly, and that on a grid of the cylinder xz - y^2 vanishes exactly on z = 0 and on x = z^3.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def cubic(t):
    return (t ** 3, t ** 2, t)


def cone(r, a):
    """The cone xz = y^2: x = r(1 + cos a), y = r sin a, z = r(1 - cos a)."""
    return (r * (1 + math.cos(a)), r * math.sin(a), r * (1 - math.cos(a)))


for t in np.linspace(-1.2, 1.2, 25):
    x, y, z = cubic(t)
    assert abs(x * z - y * y) < 1e-12 and abs(y - z * z) < 1e-12
for r in np.linspace(-1, 1, 9):
    for a in np.linspace(0, 2 * math.pi, 13):
        x, y, z = cone(r, a)
        assert abs(x * z - y * y) < 1e-12
for x in np.linspace(-1.5, 1.5, 31):
    for z in np.linspace(-1.1, 1.1, 23):
        y = z * z   # a point of the cylinder
        on_cone = abs(x * z - y * y) < 1e-9
        assert on_cone == (abs(z) < 1e-9 or abs(x - z ** 3) < 1e-9)

ALT = ("Two translucent surfaces in space with axes x, y, z: a parabolic cylinder y = z^2 and a double cone "
       "xz = y^2. A thick curve, the twisted cubic, runs along both. A dashed line on the x-axis, y = z = 0, also "
       "lies on both surfaces. Each surface carries its equation.")

T, XR = 1.1, 1.4


@figure("a7-kpit-opening", size=(WIDE * 0.8, 3.0), view=(-50, 20), alt=ALT)
def opening(c):
    zs = np.linspace(-T, T, 17)
    xs = np.linspace(-XR, XR, 9)
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            x0, x1, z0, z1 = xs[i], xs[i + 1], zs[j], zs[j + 1]
            c.polygon3([(x0, z0 ** 2, z0), (x1, z0 ** 2, z0), (x1, z1 ** 2, z1), (x0, z1 ** 2, z1)],
                       fill="muted", k=0.85, opacity=0.45, edge=None)
    rs = np.linspace(-0.75, 0.75, 9)
    angs = np.linspace(0, 2 * math.pi, 25)
    for i in range(len(rs) - 1):
        for j in range(len(angs) - 1):
            pts = [cone(rs[i], angs[j]), cone(rs[i + 1], angs[j]), cone(rs[i + 1], angs[j + 1]),
                   cone(rs[i], angs[j + 1])]
            c.polygon3(pts, fill="accent", k=0.8, opacity=0.4, edge=None)
    ts = np.linspace(-T, T, 61)
    for a, b in zip(ts[:-1], ts[1:]):
        c.segment3(cubic(a), cubic(b), color="accent", width=1.6)
    c.segment3((-XR, 0, 0), (XR, 0, 0), color="ink", width=1.0, dash="dashed")
    c.axes3(length=(1.9, 1.6, 1.4), labels=("x", "y", "z"))
    c.label(cubic(1.1), "C", pos="right", color="accent", size="small")
    c.label((-XR, 0, 0), "L", pos="left", size="small")
    c.label((XR, T ** 2, -T), "y = z^2", pos="right", size="footnotesize", color="muted")
    c.label(cone(-0.75, math.pi / 2), "xz = y^2", pos="left", size="footnotesize", color="accent")
