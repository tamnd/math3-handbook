"""P8, Chapter 10, fig:chn-ellipsoid. Nets of an ellipse with one radius for all parts.

The ellipse has the half-axes 1 and 1/sqrt(2). For the radii 1/2 and 1/4 the program takes a hexagonal lattice whose
disks cover the plane, tries shifts, and keeps the shift with the fewest disks that meet the ellipse. A centre outside
the ellipse moves to the nearest point of the ellipse. The program checks on a fine grid that the disks cover the
ellipse.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HALF = 1 / math.sqrt(2)
RIM = np.array([(math.cos(u), HALF * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 721)])
g = np.arange(-1, 1.0001, 0.02)
INSIDE = np.array([(x, y) for x in g for y in g if x * x + 2 * y * y <= 1])
BODY = np.concatenate([INSIDE, RIM])


def net(r):
    best = None
    i, j = np.meshgrid(np.arange(-8, 9), np.arange(-8, 9))
    lattice = np.stack([(i + (j % 2) / 2).ravel() * r * math.sqrt(3), j.ravel() * 1.5 * r], axis=1) * 0.995
    for sx in np.linspace(0, r * math.sqrt(3), 12, endpoint=False):
        for sy in np.linspace(0, 1.5 * r, 12, endpoint=False):
            centres = lattice + (sx, sy)
            d = np.hypot(*(BODY[:, None, :] - centres[None, :, :]).transpose(2, 0, 1))
            keep = np.unique(d.argmin(axis=1))
            if best is None or len(keep) < len(best):
                best = centres[keep]
    out = []
    for c in best:
        if c[0] ** 2 + 2 * c[1] ** 2 > 1:
            c = RIM[int(np.hypot(*(RIM - c).T).argmin())]
        out.append((float(c[0]), float(c[1])))
    return out


NETS = {0.5: net(0.5), 0.25: net(0.25)}
for r, pts in NETS.items():
    d = np.hypot(*(BODY[:, None, :] - np.array(pts)[None, :, :]).transpose(2, 0, 1)).min(axis=1)
    assert d.max() <= r
    assert all(x * x + 2 * y * y <= 1 + 1e-9 for x, y in pts)
assert len(NETS[0.5]) < len(NETS[0.25])

ALT = ("Two copies of a flat ellipse. (a) A few large circles cover it. (b) Many circles of half the radius cover "
       "it. Each circle has a dot at its centre.")


@figure("p8-chn-ellipsoid", size=(FULL, 1.95), panels=2, alt=ALT)
def ellipsoid(a, b):
    for c, r, name in ((a, 0.5, "\\frac12"), (b, 0.25, "\\frac14")):
        c.view(-1.4, 1.4, -1.17, 1.17)
        c.region([tuple(map(float, p)) for p in RIM[::5]], color="muted", k=0.85)
        for p in NETS[r]:
            c.circle(p, r, color="accent", width=0.7)
        c.path([tuple(map(float, p)) for p in RIM[::5]], color="ink", width=1.1, closed=True)
        c.points(NETS[r], color="ink", r=1.2)
        c.caption = f"$\\varepsilon = {name}$"
