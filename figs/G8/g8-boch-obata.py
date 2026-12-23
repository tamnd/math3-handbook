"""G8, Chapter 12, fig:boch-obata.

(a) The height f = z on the unit sphere, with the maximum p. Its level lines at the distances k pi/8, k = 1, ..., 7, from p have the
heights cos(k pi/8). The geodesics from p are the meridians, and they meet at q. (b) Along a geodesic f = cos t, and the field J that
separates the geodesics has the length sin t.

The program checks Hess f = -f g by the second derivative along great circles, and |J| by the difference of two meridians.
"""

import math

import numpy as np

from g8bochkit import near_faces, on_surface
from g8lcckit import Scene, east, grid, north, sphere
from g8rcurkit import Plot
from mhb.figlib import FULL, figure

for phi, t in ((0.6, 0.2), (1.9, 1.0)):
    p = sphere(phi, t)
    for v in (east(t), north(phi, t), (east(t) + north(phi, t)) / math.sqrt(2)):
        c = [(math.cos(h) * p + math.sin(h) * v)[2] for h in (-1e-4, 0, 1e-4)]
        assert abs((c[0] - 2 * c[1] + c[2]) / 1e-8 + p[2]) < 1e-6
    assert abs(np.linalg.norm(sphere(phi, t + 1e-5) - sphere(phi, t - 1e-5)) / 2e-5 - math.sin(phi)) < 1e-8
ALT = ("Two panels. A sphere with seven horizontal circles and with meridians from the top point p to the bottom point q. A plot over the "
       "interval from 0 to pi with the falling curve cos t and the arch sin t.")


@figure("g8-boch-obata", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.35), share=False, view=(-60, 20), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.45, 0.9), opacity=0.7)
    near_faces(s, lambda x: x)
    for k in range(1, 8):
        on_surface(s, [sphere(k * math.pi / 8, t) for t in np.linspace(0, 2 * math.pi, 145)], lambda x: x, color="series1", width=0.9,
                   hidden={"color": "series1", "width": 0.6})
    for j in range(12):
        on_surface(s, [sphere(t, j * math.pi / 6) for t in np.linspace(0, math.pi, 73)], lambda x: x, color="ink", width=0.5,
                   hidden={"color": "ink", "width": 0.4})
    s.draw()
    a.point((0, 0, 1), "p", pos="above", r=1.7)
    a.point((0, 0, -1), "q", pos="below", r=1.7)
    b.camera = None
    p = Plot(b, (0, math.pi), (-1.05, 1.15), W=3.2, H=2.2, origin=(0, 0),
             xticks=[(math.pi / 2, r"\frac{\pi}{2}"), (math.pi, r"\pi")], yticks=[(1, "1"), (-1, "-1")])
    b.label((3.35, p.y(0)), "t", pos="above", size="footnotesize")
    p.f(math.cos, 0, math.pi, color="series1", width=1.4)
    p.f(math.sin, 0, math.pi, color="series2", width=1.4, dash="dashed")
    p.label((2.3, math.cos(2.3)), "f", pos="below left", color="series1")
    p.label((2.3, math.sin(2.3)), "|J|", pos="above right", color="series2")
