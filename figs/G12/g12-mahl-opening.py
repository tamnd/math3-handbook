"""G12, Chapter 12, fig:mahl-opening.

Three random lattices of covolume 1 and one region of area 5: the lattice points in a window, those in the region large.

The program draws the lattices by the rule of alg:mahl-sample, computes the area of the region, checks the covolumes, and
counts the nonzero points in the region.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

W = 2.6


def lattice(r):
    """A reduced basis, as two complex numbers, of a random lattice."""
    x = math.sin((r.random() - 0.5) * math.pi / 3)
    y = math.sqrt(1 - x * x) / (1 - r.random())
    v = np.exp(2j * math.pi * r.random()) / math.sqrt(y)
    return v, v * complex(x, y)


T = np.linspace(0, 2 * math.pi, 361)[:-1]
SHAPE = 1 + 0.28 * np.cos(3 * T + 0.6) + 0.16 * np.sin(2 * T)
SHAPE *= math.sqrt(5 / (np.mean(SHAPE ** 2) * math.pi))
EDGE = SHAPE * np.exp(1j * T)
assert abs(0.5 * np.sum((EDGE.conj() * np.roll(EDGE, -1)).imag) - 5) < 2e-3
assert SHAPE.max() < W


def inside(z):
    return abs(z) < np.interp(np.angle(z) % (2 * math.pi), T, SHAPE, period=2 * math.pi)


RNG = np.random.default_rng(5)
ROWS = []
while len(ROWS) < 3:
    v, w = lattice(RNG)
    assert abs((v.conjugate() * w).imag - 1) < 1e-12
    pts = [m * v + k * w for m in range(-20, 21) for k in range(-20, 21)]
    pts = [z for z in pts if max(abs(z.real), abs(z.imag)) < W]
    n = sum(1 for z in pts if inside(z) and abs(z) > 1e-9)
    if n == (4, 6, 5)[len(ROWS)] and abs(v) > 0.6:
        ROWS.append((pts, n))
ALT = ("Three panels with the same shaded region around the origin and three different lattices of points. The region has "
       "4, 6 and 5 nonzero lattice points.")


@figure("g12-mahl-opening", size=(FULL, 2.05), panels=3, alt=ALT)
def picture(a, b, d):
    for c, (pts, n) in zip((a, b, d), ROWS):
        c.polygon([(z.real, z.imag) for z in EDGE], fill=tint("accent", 0.75), color="accent", width=1.0, layer=1)
        for z in pts:
            if abs(z) < 1e-9:
                c.point((0, 0), color="ink", hollow=True, r=1.7)
            elif inside(z):
                c.point((z.real, z.imag), color="ink", r=2.0)
            else:
                c.point((z.real, z.imag), color="muted", r=0.9)
        c.path([(-W, -W), (W, -W), (W, W), (-W, W)], closed=True, color="light", width=0.5, layer=0)
        c.caption = f"{n} points"
