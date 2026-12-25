"""G9, Chapter 10, fig:exot-opening. One sphere with two grids.

(a) Meridians and parallels. (b) The meridians turn above the equator: the point with the latitude t > 0 is moved by the angle K t along its
parallel. The map is a homeomorphism, and its derivative in the direction of t has a jump at t = 0. The program checks the jump.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

K = 1.0                                                         # the angle of the turn for one unit of latitude
TILT = math.radians(20)


def turn(lon, lat):
    return lon + K * np.maximum(lat, 0)


e = 1e-6
assert np.allclose((turn(0.3, e) - turn(0.3, 0)) / e, K) and np.allclose((turn(0.3, 0) - turn(0.3, -e)) / e, 0)


def project(lon, lat):
    """The two coordinates in the picture and the depth, which is positive in front."""
    x, y, z = np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lat) * np.cos(lon)
    return x, y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)


ALT = ("Two balls. The first one has the usual net of meridians and parallels. On the second one the meridians are the same below the "
       "equator, and above it they lean to the right, with a corner at each crossing with the equator.")


def visible(ax, x, y, z, **kw):
    """Draws the part of a curve that lies in front."""
    run = []
    for p in [*zip(x, y, z), (0, 0, -1)]:
        if p[2] >= 0:
            run.append(p[:2])
        else:
            if len(run) > 1:
                ax.path(run, **kw)
            run = []


@figure("g9-exot-opening", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def opening(a, b):
    lat = np.concatenate([np.linspace(-math.pi / 2, 0, 31), np.linspace(0, math.pi / 2, 41)[1:]])
    lon = np.linspace(-math.pi, math.pi, 121)
    for ax, bend, colour in ((a, False, "series1"), (b, True, "series2")):
        ax.view(-1.6, 1.6, -1.12, 1.12)
        ax.circle((0, 0), 1, color="ink", width=1.1, fill=tint(colour, 0.92))
        for t in np.radians([-60, -30, 30, 60]):
            visible(ax, *project(lon, np.full_like(lon, t)), color="muted", width=0.5)
        for m in np.radians(np.arange(-180, 180, 20)):
            visible(ax, *project(turn(m, lat) if bend else np.full_like(lat, m), lat), color=colour, width=0.9)
        visible(ax, *project(lon, np.zeros_like(lon)), color="ink", width=1.2)
