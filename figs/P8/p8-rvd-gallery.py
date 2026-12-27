"""P8, Chapter 2, fig:rvd-gallery. Five isotropic laws in the plane.

(a) The uniform law on the circle of radius sqrt(2). (b) The four points (+-1, +-1). (c) A Gaussian sample with the
level circles of radius 1 and 2. (d) sqrt(2) e_1 and sqrt(2) e_2. (e) sqrt(2) u_k for three unit vectors with angles of
120 degrees. The program checks for the laws (b), (d) and (e) that the matrix of the second moments is the identity.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = math.sqrt(2)
CUBE = np.array([(1, 1), (-1, 1), (-1, -1), (1, -1)], dtype=float)
BASIS = R * np.eye(2)
TRI = R * np.array([(math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)) for k in range(3)])
for P in (CUBE, BASIS, TRI):
    assert np.allclose(P.T @ P / len(P), np.eye(2))
T = np.linspace(0, 2 * math.pi, 3601)[:-1]
RING = R * np.stack([np.cos(T), np.sin(T)], axis=1)
assert np.allclose(RING.T @ RING / len(RING), np.eye(2))
CLOUD = np.random.default_rng(8).standard_normal((120, 2))

ALT = ("Five small panels with the same axes. (a) A circle of radius 1.41. (b) The four corners of a square on a "
       "dashed circle of the same radius. (c) A round cloud of points with the dashed circle between two solid ones. "
       "(d) Two points on the dashed circle, one on each axis. (e) Three points on the dashed circle with equal "
       "angles.")


@figure("p8-rvd-gallery", size=(FULL, 1.3), panels=5, alt=ALT)
def gallery(a, b, c, d, e):
    for p in (a, b, c, d, e):
        p.view(-2.5, 2.5, -2.5, 2.5)
        p.segment((-2.4, 0), (2.4, 0), color="muted", width=0.4)
        p.segment((0, -2.4), (0, 2.4), color="muted", width=0.4)
        if p is not a:
            p.circle((0, 0), R, color="ink", width=0.5, dash="dashed")
    a.circle((0, 0), R, color="accent", width=1.2)
    for q in CLOUD:
        if max(abs(q)) < 2.4:
            c.point(q, color="accent", r=0.55)
    for r in (1, 2):
        c.circle((0, 0), r, color="muted", width=0.6)
    for p, pts in ((b, CUBE), (d, BASIS), (e, TRI)):
        for q in pts:
            p.point(q, color="accent", r=2.0)
    a.caption, b.caption, c.caption = "sphere", "cube", "Gaussian"
    d.caption, e.caption = "basis", "triangle"
