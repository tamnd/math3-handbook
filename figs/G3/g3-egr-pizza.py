"""G3, Chapter 7, fig:egr-pizza.

A slice of pizza: the sector of the plane with its tip at the origin, radius 1 and angle 40 degrees, held at its
crust, the arc of radius 1. A point at distance rho from the tip and at the angle phi from the axis of the slice has
the flat coordinates s = 1 - rho cos(phi) (distance from the crust along the axis) and w = rho sin(phi) (across).
Left: the slice bends along its length, (s, w) -> (P(s), w) with the unit speed curve
P(s) = (int_0^s cos(0.9 r^2) dr, -int_0^s sin(0.9 r^2) dr) in the vertical plane of the axis, so the tip droops.
Right: the crust is curved, (s, w) -> (s, 0.6 sin(w/0.6), 0.6 (1 - cos(w/0.6))), a piece of a cylinder whose rulings
run along the axis, so the slice stays straight along its length.

The method: the program checks that both shapes keep lengths, E = 1, F = 0, G = rho^2 in the coordinates
(rho, phi), by central differences.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

HALF = math.radians(20)
RW = 0.6


def flat_coords(rho, phi):
    return 1 - rho * math.cos(phi), rho * math.sin(phi)


def droop(rho, phi):
    s, w = flat_coords(rho, phi)
    px, pz = exact_profile(s)
    return np.array([px, w, pz])


def exact_profile(s, n=200):
    """P(s) by Simpson's rule with n steps."""
    rs = np.linspace(0, s, n + 1)
    th = 0.9 * rs ** 2
    wts = np.ones(n + 1)
    wts[1:-1:2], wts[2:-1:2] = 4, 2
    hh = s / n
    return float((wts * np.cos(th)).sum() * hh / 3), -float((wts * np.sin(th)).sum() * hh / 3)


def curl(rho, phi):
    s, w = flat_coords(rho, phi)
    return np.array([s, RW * math.sin(w / RW), RW * (1 - math.cos(w / RW))])


for f in (droop, curl):
    for rho, phi in ((0.3, 0.1), (0.7, -0.25), (0.95, 0.3)):
        xr, xp = partials(f, rho, phi)
        assert abs(xr @ xr - 1) < 1e-6 and abs(xr @ xp) < 1e-6 and abs(xp @ xp - rho * rho) < 1e-6
ALT = ("Two panels, each with a pointed slice of pizza held at its wide curved crust. Left: the slice is flat across "
       "its width and its tip bends down. Right: the crust is curved into an arc, and the slice sticks straight out "
       "without bending down.")


def slice_of(ax, f):
    s = Scene(ax)
    s.surface(grid(f, 0.02, 1, -HALF, HALF, 12, 8), color="series2", edge="series2", width=0.03, k=(0.3, 0.8))
    s.curve([f(1, p) for p in np.linspace(-HALF, HALF, 17)], color="series2", width=3.0, bias=0.05)
    s.curve([f(r, 0) for r in np.linspace(0.02, 1, 17)], color="ink", width=0.6, dash="dashed", bias=0.05)
    s.draw()


@figure("g3-egr-pizza", size=(FULL, 2.0), panels=2, share=True, view=(-35, 22), alt=ALT)
def pizza(a, b):
    slice_of(a, droop)
    slice_of(b, curl)
