"""G3, Chapter 7, fig:egr-orange.

Left: the unit sphere cut along eight meridians into gores of width pi/4, coloured in turn. Right: each gore laid flat
by (lambda, phi) -> (lambda_0 + (lambda - lambda_0) cos phi, phi), where lambda_0 is the longitude of its central
meridian and phi the latitude. This keeps lengths along the central meridian and along each parallel. Neighbouring
gores touch on the equator; at the latitude phi the gap between them is (pi/4)(1 - cos phi).

The method: the program checks that the flat map keeps the length of the central meridian and of each parallel
arc of a gore, by sums of short chords, and that the gaps are 0 at the equator and grow toward the poles.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

NG = 8
DL = 2 * math.pi / NG


def sphere(lam, phi):
    return np.array([math.cos(phi) * math.cos(lam), math.cos(phi) * math.sin(lam), math.sin(phi)])


def flat(k, lam, phi):
    lam0 = (k + 0.5) * DL
    return np.array([lam0 + (lam - lam0) * math.cos(phi), phi])


def chord_length(pts):
    pts = np.asarray(pts)
    return float(np.linalg.norm(pts[1:] - pts[:-1], axis=1).sum())


for phi in (-1.2, -0.4, 0.0, 0.7, 1.4):
    lams = np.linspace(0, DL, 400)
    on_sphere = chord_length([sphere(t, phi) for t in lams])
    on_plane = chord_length([flat(0, t, phi) for t in lams])
    assert abs(on_sphere - on_plane) < 1e-5
    gap = flat(1, DL, phi)[0] - flat(0, DL, phi)[0]
    assert abs(gap - DL * (1 - math.cos(phi))) < 1e-12 and (gap > 0) == (phi != 0)
phis = np.linspace(-math.pi / 2, math.pi / 2, 600)
assert abs(chord_length([flat(0, DL / 2, p) for p in phis]) - math.pi) < 1e-9
ALT = ("Two panels. Left: a ball divided by eight meridians into segments like those of an orange, in two "
       "alternating colours. Right: the eight segments laid flat in a row; each is a pointed lens shape, and "
       "neighbouring lenses touch only at their widest point, on a horizontal line.")
COLORS = ["series1", "series2"]


@figure("g3-egr-orange", size=(FULL, 2.2), panels=2, ratios=(0.8, 1.4), share=False, view=(-60, 20), alt=ALT)
def orange(a, b):
    s = Scene(a)
    for k in range(NG):
        c = COLORS[k % 2]
        s.surface(grid(sphere, k * DL, (k + 1) * DL, -math.pi / 2, math.pi / 2, 3, 14), color=c, edge=c,
                  width=0.03, k=(0.3, 0.85))
    s.draw()
    b.camera = None
    for k in range(NG):
        c = COLORS[k % 2]
        right = [flat(k, (k + 1) * DL, p) for p in phis[::20]] + [flat(k, (k + 1) * DL, math.pi / 2)]
        left = [flat(k, k * DL, p) for p in phis[::-20]] + [flat(k, k * DL, -math.pi / 2)]
        b.region(right + left, color=c, k=0.6, edge=c, width=0.5)
    b.segment((-0.1, 0), (2 * math.pi + 0.1, 0), color="muted")
    b.label((2 * math.pi + 0.1, 0), r"\text{equator}", pos="right", size="footnotesize")
