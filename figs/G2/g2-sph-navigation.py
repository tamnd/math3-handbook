"""G2, Chapter 7, fig:sph-navigation. From London to Tokyo along a great circle and along a rhumb line.

London is at 51.5074 N, 0.1278 W and Tokyo at 35.6762 N, 139.6503 E. On a sphere of radius 6371 km the great circle
route has the length 6371 d = 9559 km, with d from alg:sph-solve, and it passes north of 70 degrees. The rhumb line
keeps one compass bearing; on a Mercator map it is straight, and it has the length 11294 km. The program computes
both routes and checks the two lengths.
"""

import math

import numpy as np

from mhb.figlib import figure
from sphkit import View, circle, slerp, sph

R = 6371.0
L, T = (51.5074, -0.1278), (35.6762, 139.6503)
pL, pT = sph(*L), sph(*T)
d = math.atan2(np.linalg.norm(np.cross(pL, pT)), pL @ pT)
assert round(R * d) == 9559
gc = slerp(pL, pT, 200)
assert max(math.degrees(math.asin(p[2])) for p in gc) > 70


def psi(f):
    return math.log(math.tan(math.pi / 4 + f / 2))


f1, f2 = math.radians(L[0]), math.radians(T[0])
l1, l2 = math.radians(L[1]), math.radians(T[1])
q = (f2 - f1) / (psi(f2) - psi(f1))
assert round(R * math.hypot(f2 - f1, q * (l2 - l1))) == 11294
rhumb = []
for t in np.linspace(0, 1, 200):
    ps = psi(f1) + t * (psi(f2) - psi(f1))
    f = 2 * math.atan(math.exp(ps)) - math.pi / 2
    rhumb.append(sph(math.degrees(f), math.degrees(l1 + t * (l2 - l1))))

V = View(58, 70)

ALT = ("A globe seen from above northern Asia, with parallels of latitude and meridians drawn thin. Two routes join "
       "London, on the left, and Tokyo, on the right. The great circle route arcs far to the north, over the Arctic "
       "edge of Siberia. The rhumb line, which keeps one compass bearing, runs further south and is longer.")


@figure("g2-sph-navigation", size=(2.9, 2.6), alt=ALT)
def navigation(c):
    V.outline(c)
    for lat in (0, 30, 60):
        V.curve(c, circle(np.array([0, 0, 1.0]), math.sin(math.radians(lat))), color="muted", width=0.35,
                back=False)
    for lon in range(0, 180, 30):
        V.curve(c, circle(sph(0, lon + 90)), color="muted", width=0.35, back=False)
    V.curve(c, rhumb, color="ink", width=1.1, back=False)
    V.curve(c, gc, color="accent", width=1.4, back=False)
    V.point(c, pL)
    V.point(c, pT)
    # The names sit on the grid of parallels and meridians, so each has a halo.
    c.text(V.P(pL), "London", pos="left", size="footnotesize", halo=True)
    c.text(V.P(pT), "Tokyo", pos="right", size="footnotesize", halo=True)
