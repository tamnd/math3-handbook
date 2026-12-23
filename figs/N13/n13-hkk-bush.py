"""N13, Chapter 12, fig:hkk-bush. A bush of 19 tubes of length 1 and width 0.05 through one point in space.

The program checks that the lines of the directions have distances of at least 0.2 on the sphere.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL, W = 25, 18, 0.05
RINGS = [(0, 1, 0), (24, 6, 10), (48, 12, 0)]
E = []
for tilt, n, start in RINGS:
    for j in range(n):
        t, p = math.radians(tilt), math.radians(start + 360 * j / n)
        E.append(np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)]))
assert len(E) == 19
assert min(min(np.linalg.norm(a - b), np.linalg.norm(a + b)) for i, a in enumerate(E) for b in E[:i]) >= 0.2

EYE = np.array([math.cos(math.radians(EL)) * math.cos(math.radians(AZ)), math.cos(math.radians(EL)) * math.sin(math.radians(AZ)),
                math.sin(math.radians(EL))])

ALT = "Nineteen thin tubes in space through one common point. They spread like a bundle of straws, upward and downward."


@figure("n13-hkk-bush", size=(FULL * 0.7, 2.5), view=(AZ, EL), alt=ALT)
def bush(c):
    halves = []
    for e in E:
        for s in (1, -1):
            halves.append((s * float(e @ EYE), s * e))
    for depth, e in sorted(halves, key=lambda h: h[0]):  # from the back to the front
        n = np.cross(e, EYE)
        n = n / np.linalg.norm(n)
        m = np.cross(e, n)
        cap = [0.5 * e + W / 2 * (math.cos(a) * n + math.sin(a) * m) for a in np.linspace(0, 2 * math.pi, 33)[:-1]]
        n = n * W / 2
        tint = f"accent!{round(30 + 25 * depth)}"        # nearer tubes are darker
        if depth <= 0:              # the end is behind the tube
            c.path(cap, color="accent", width=0.5, closed=True, fill=tint)
        c.path([-n, 0.5 * e - n, 0.5 * e + n, n], color=None, closed=True, fill=tint)
        for side in (-n, n):
            c.segment(side, 0.5 * e + side, color="accent", width=0.5)
        if depth > 0:
            c.path(cap, color="accent", width=0.5, closed=True, fill="accent!12")
    c.point((0, 0, 0), color="ink", r=1.4)
