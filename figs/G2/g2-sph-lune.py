"""G2, Chapter 7, fig:sph-lune. A lune with the angle theta.

The lune lies between two half great circles from the north pole N to the south pole -N, here the meridians of
longitude 0 and 70 degrees, so theta = 70 degrees. Its area is 2 theta, by prop:sph-lune-area.
"""

import math

import numpy as np

from mhb.figlib import figure
from sphkit import View, circle, sph

TH = 70
N = np.array([0, 0, 1.0])
V = View(18, 30)
m0 = [sph(90 - t, 0) for t in np.linspace(0, 180, 90)]
m1 = [sph(90 - t, TH) for t in np.linspace(0, 180, 90)]
assert all(V.front(p) for p in m0[:60] + m1[:60])

ALT = ("A sphere with the north pole N and the south pole minus N. Two half great circles join them, and the region "
       "between them, a lune shaped like a slice of an orange, is shaded. The angle theta between the two half "
       "circles is marked at N.")


@figure("g2-sph-lune", size=(2.0, 2.3), alt=ALT)
def lune(c):
    V.outline(c)
    V.curve(c, circle(N), color="muted", width=0.5)
    V.region(c, m0 + m1[::-1])
    V.curve(c, m0, color="accent", width=1.2)
    V.curve(c, m1, color="accent", width=1.2)
    th = V.angle(c, N, sph(0, 0), sph(0, TH), r=0.3, label=r"\theta", pos="below")
    assert abs(math.degrees(th) - TH) < 1e-9
    V.point(c, N, "N", pos="above")
    V.point(c, -N, "-N", pos="below")
