"""G5, Chapter 1, fig:htpy-punctured-plane. The plane minus the origin shrinking onto the unit circle.

The homotopy is H(x, t) = (1 - t) x + t x / |x|. Each point moves along its ray to x / |x|: points outside the
circle move in, points inside move out. The arrows show the motion of 24 points: 12 at radius 2.2 and 12 at radius
0.45, on 12 rays. The grey circle is the image under H_{1/2} of the circle of radius 2.2. The program checks that
this image is the circle of radius 1.6, and that no stage meets the origin.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure


def H(x, t):
    x = np.asarray(x, float)
    return (1 - t) * x + t * x / np.linalg.norm(x)


RAYS = [2 * math.pi * k / 12 for k in range(12)]
OUT, IN = 2.2, 0.45
STARTS = [r * np.array([math.cos(a), math.sin(a)]) for a in RAYS for r in (OUT, IN)]
assert len(STARTS) == 24
assert all(abs(np.linalg.norm(H(p, 0.5)) - (1.6 if np.linalg.norm(p) > 1 else 0.725)) < 1e-12 for p in STARTS)
assert abs(np.linalg.norm(H((OUT, 0), 0.5)) - 1.6) < 1e-12
assert min(np.linalg.norm(H(p, t)) for p in STARTS for t in np.linspace(0, 1, 11)) > 0.4

ALT = ("The punctured plane with a hollow dot at the origin and the unit circle. Twelve arrows point inward from "
       "far away onto the circle, and twelve short arrows point outward from near the origin onto the circle. "
       "A grey circle lies between the far points and the unit circle.")


@figure("g5-htpy-punctured-plane", size=(HALF + 0.6, HALF + 0.4), alt=ALT)
def plot(c):
    c.circle((0, 0), 1.6, color="muted", width=0.6)
    c.circle((0, 0), 1.0, color="accent", width=1.2)
    for p in STARTS:
        q = H(p, 0.93)
        c.arrow(p, q, width=0.6)
        c.point(p, r=1.0)
    c.point((0, 0), hollow=True, r=1.8)
    c.label((0, 0), "0", pos="below", size="footnotesize")
    c.label((math.cos(0.26), math.sin(0.26)), "S^1", pos="15", size="footnotesize", gap=3, halo=True)
    c.label((1.6 * math.cos(1.31), 1.6 * math.sin(1.31)), "H_{1/2}", pos="75", color="muted", halo=True,
            size="footnotesize")
