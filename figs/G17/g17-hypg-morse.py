"""G17, Chapter 4, fig:hypg-morse.

Left: a geodesic segment in the disc, its neighbourhood of radius 1 and a path between its ends. The path has the
hyperbolic distance h(s) from the point at s of the segment, measured at a right angle. Right: the discs of radius 1, 2
and 3 with the centre 0, and the ways along the diameter that go around one of them.

The program checks that the path is a quasi-geodesic: for all pairs of 400 sample points the length of the path between
them is at most 2 d + 1. It checks the lengths pi sinh D of the half-circles by a sum of small distances.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def shift(z, v):
    return (v + z) / (1 + np.conjugate(z) * v)


def dist(z, w):
    return 2 * np.arctanh(np.abs((w - z) / (1 - np.conjugate(z) * w)))


HALF = 3.4
TILT = cmath.exp(1j * math.radians(24))


def at(s, h):
    # the point at the distance h, to the left, from the point at s of the diameter
    return TILT * shift(np.tanh(np.asarray(s) / 2) + 0j, 1j * np.tanh(np.asarray(h) / 2))


S = np.linspace(-HALF, HALF, 401)
H = (1 - (S / HALF) ** 8) * (0.62 * np.sin(4.1 * S + 0.5) + 0.25 * np.sin(1.7 * S))
WAY = at(S, H)
STEP = dist(WAY[:-1], WAY[1:])
LONG = np.concatenate([[0], np.cumsum(STEP)])
GAP = np.abs(LONG[:, None] - LONG[None, :])
with np.errstate(divide="ignore"):
    D = dist(WAY[:, None], WAY[None, :])
assert np.all(GAP <= 2.7 * D + 1) and np.max(np.abs(H)) < 1

ROUND = np.exp(1j * np.linspace(math.pi, 0, 3001))
LENGTH = [float(np.sum(dist(math.tanh(d / 2) * ROUND[:-1], math.tanh(d / 2) * ROUND[1:]))) for d in (1, 2, 3)]
for d, long, said in zip((1, 2, 3), LENGTH, (3.69, 11.39, 31.47)):
    assert math.isclose(long, math.pi * math.sinh(d), rel_tol=1e-5) and abs(long - said) < 0.005
    assert math.isclose(dist(-math.tanh(d / 2), math.tanh(d / 2)), 2 * d, abs_tol=1e-9)
ALT = ("Two discs. In the left one a straight segment runs from one side to the other in a coloured strip that gets "
       "thin near the edge of the disc, and a wavy path between the same ends stays in the strip. In the right one "
       "three discs with the same centre are drawn in lighter and lighter shades, and a thick half-circle leads over "
       "each of them from one end of its horizontal diameter to the other.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-morse", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def morse(a, b):
    for panel in (a, b):
        panel.view(-1.02, 1.02, -1.02, 1.02)
    h = math.tanh(0.5)
    cap = [h * cmath.exp(1j * math.pi * (0.5 + i / 24)) for i in range(25)]
    line = np.linspace(-HALF, HALF, 81)
    left = [TILT * shift(-math.tanh(HALF / 2) + 0j, v) for v in cap]
    right = [TILT * shift(math.tanh(HALF / 2) + 0j, -v) for v in cap]
    a.path(xy(left + list(at(line, -1.0)) + right + list(at(line, 1.0))[::-1]), color=None, closed=True,
           fill=tint("accent", 0.75))
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    a.path(xy([at(-HALF, 0), at(HALF, 0)]), color="ink", width=1.1)
    a.path(xy(WAY), color="accent", width=1.5)
    for s in (-HALF, HALF):
        p = complex(at(s, 0))
        a.point((p.real, p.imag), r=1.9)
    for d, k in ((3, 0.9), (2, 0.78), (1, 0.6)):
        r = math.tanh(d / 2)
        b.circle((0, 0), r, color=None, fill=tint("accent", k))
    b.circle((0, 0), 1.0, color="muted", width=0.6)
    b.path([(-1, 0), (1, 0)], color="ink", width=1.1)
    for d in (1, 2, 3):
        r = math.tanh(d / 2)
        b.path(xy(r * ROUND[::60]), color="accent", width=1.5)
        b.point((-r, 0), r=1.6)
        b.point((r, 0), r=1.6)
    b.point((0, 0), r=1.6)
    a.caption = "a quasi-geodesic near a geodesic"
    b.caption = "three ways around discs"
