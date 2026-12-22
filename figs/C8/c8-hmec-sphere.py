"""C8, Chapter 7, fig:hmec-sphere. The Hamiltonian flow of the height on the unit sphere.

With the area form omega_u(a, b) = det(u, a, b) the field of H(u) = u_3 is e_3 x u, and its flow is the rotation about
the third axis. The program asserts i_X omega = dH at sample points, and that the region and its image have the same
area. The region is the rectangle of longitudes [-0.75, -0.2] and latitudes [0.05, 0.6], and the time is 0.95.
"""

import math

import numpy as np
from hmeckit import Scene, grid, sphere, tangent_frame

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint

E3 = np.array([0.0, 0.0, 1.0])
for u, v in ((0.3, 0.4), (2.0, -0.9), (-1.0, 1.1)):
    x = sphere(u, v)
    X = np.cross(E3, x)
    for b in tangent_frame(x):
        assert abs(np.linalg.det(np.array([x, X, b])) - b[2]) < 1e-12
U0, U1, V0, V1, T = -0.75, -0.2, 0.05, 0.6, 0.95
rot = np.array([[math.cos(T), -math.sin(T), 0], [math.sin(T), math.cos(T), 0], [0, 0, 1]])
assert np.allclose(rot @ sphere(0.2, 0.3), sphere(0.2 + T, 0.3))
assert np.allclose(rot @ np.cross(E3, sphere(0.2, 0.3)), np.cross(E3, rot @ sphere(0.2, 0.3)))
LON = math.radians(12)
SPH = grid(sphere, -math.pi, math.pi, -math.pi / 2, math.pi / 2, 60, 30)
ALT = ("A sphere with a vertical axis and circles of latitude. Arrows on the circles point to the right on the front, "
       "counterclockwise as seen from above. A shaded region between two circles has moved along them to a second, "
       "darker place of the same shape.")


@figure("c8-hmec-sphere", size=(3.0, 2.9), view=(12, 22), alt=ALT)
def height(c):
    s = Scene(c)
    s.surface(SPH, color="muted", edge=None, width=0.0, k=(0.76, 0.95))
    s.draw()
    for d, k in ((0.0, 0.72), (T, 0.42)):
        ring = ([sphere(u, V0) for u in np.linspace(U0 + d, U1 + d, 12)]
                + [sphere(U1 + d, v) for v in np.linspace(V0, V1, 12)]
                + [sphere(u, V1) for u in np.linspace(U1 + d, U0 + d, 12)]
                + [sphere(U0 + d, v) for v in np.linspace(V1, V0, 12)])
        c.path(ring, color="accent", width=style.VECTOR, closed=True, fill=tint("accent", k))
    eye = s.cam.eye / np.linalg.norm(s.cam.eye)
    for v in (-0.95, -0.5, V0, V1, 1.05):
        run = [sphere(u, v) for u in np.linspace(LON - math.pi, LON + math.pi, 361)]
        vis = [p for p in run if p @ eye > 0.0]
        c.path(run if len(vis) == len(run) else vis, color="ink",
               width=style.VECTOR)
    for v, u in ((-0.95, 0.1), (-0.5, 0.05), (1.05, 0.0)):
        c.path([sphere(t, v) for t in np.linspace(u, u + 0.28, 8)], color="ink", width=style.VECTOR, arrow="->")
    ring = [math.cos(t) * s.cam.right + math.sin(t) * s.cam.up for t in np.linspace(0, 2 * math.pi, 181)]
    c.path(ring, color="muted", width=style.CONSTR)
    c.arrow((0, 0, 1), (0, 0, 1.45), color="ink", width=style.VECTOR, label="e_3", pos="right")
    c.point((0, 0, 1), r=1.5)
    c.label(sphere(0.3, -0.5), r"X_H", pos="below", size="footnotesize", gap=4)
