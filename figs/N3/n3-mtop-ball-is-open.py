"""N3, Chapter 2, fig:mtop-ball-is-open.

The open ball B(x, r) and a point y in it. The ball about y of radius s = r - d(x, y) lies inside B(x, r), and it
touches the circle of radius r at the point of the ray from x through y.

The method: Euclidean distance in the plane. The program checks that each sample point z of the small circle has
d(x, z) <= d(x, y) + s = r, with equality at the touching point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X, r = np.array([0.0, 0.0]), 1.0
Y = np.array([0.42, 0.24])
dxy = float(np.linalg.norm(Y - X))
s = r - dxy
assert 0 < s < r
for a in np.linspace(0, 2 * math.pi, 360):
    z = Y + s * np.array([math.cos(a), math.sin(a)])
    assert np.linalg.norm(z - X) <= r + 1e-12
T = X + r * (Y - X) / dxy
assert abs(np.linalg.norm(T - Y) - s) < 1e-12
ALT = ("A large dashed circle about a point x, the ball of radius r. A point y inside it is joined to x by a "
       "segment labelled d(x, y). A small solid circle about y, of radius s = r - d(x, y), lies inside the large "
       "circle and touches it at one point, where the ray from x through y meets the large circle.")


@figure("n3-mtop-ball-is-open", size=(FULL, 2.3), alt=ALT)
def ball(c):
    c.view(-1.15, 1.15, -1.15, 1.15)
    c.circle(tuple(X), r, color="accent", width=0.8, dash="dashed")
    c.region([(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 145)])
    c.circle(tuple(Y), s, color="ink", width=0.7)
    c.segment(tuple(X), tuple(Y), color="ink", width=0.7)
    c.segment(tuple(Y), tuple(T), color="accent", width=1.0)
    c.segment(tuple(X), (0.0, -r), color="muted", width=0.5, dash="dotted")
    c.label((0.0, -r / 2), "r", pos="left", size="footnotesize")
    c.label(tuple((X + Y) / 2), "d(x, y)", pos="below right", size="footnotesize")
    c.label(tuple((Y + T) / 2), "s", pos="below right", size="footnotesize")
    c.point(tuple(X), "x", pos="below left")
    c.point(tuple(Y), "y", pos="below")
    c.label((-0.62, 0.55), "B(x, r)", pos="center", size="footnotesize")
