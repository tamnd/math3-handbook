"""G4, Chapter 10, fig:drc-hairy-ball.

Two panels. (a) The unit sphere, drawn as its outline, with the image of the constant field e_1 of the plane
under the inverse stereographic projection P(u) = (2u, |u|^2 - 1)/(|u|^2 + 1) from the north pole. The flow lines
are the images of the lines u_2 = c, circles through the north pole, drawn on the front hemisphere; arrows show the
field dP(e_1) at points of them. (b) The unit
circle with the unit field v(x) = (-x_2, x_1) at eight points, and the arc t -> cos(pi t) x + sin(pi t) v(x),
drawn a little outside the circle, that carries one point x to -x.

The program checks that the four points P(t, c), t = -2, -0.5, 1, 3, lie on one plane with the north pole, so that
each flow line is a circle through it; that |dP(e_1)| = 2/(|u|^2 + 1) > 0 at the arrow points, so that the field
vanishes only at the pole; and that the arc has length 1 at each point, starts at x and ends at -x.
"""

import math

import numpy as np

from g4kit import Scene, stereo_north_inv
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

NP = np.array([0.0, 0.0, 1.0])
CS = (-1.6, -0.9, -0.4, 0.0, 0.4, 0.9, 1.6)
for c in CS:
    pts = [stereo_north_inv((t, c)) for t in (-2, -0.5, 1, 3)]
    m = np.array([p - NP for p in pts[:3]])
    assert abs(np.linalg.det(m)) < 1e-12
    m = np.array([p - NP for p in pts[1:]])
    assert abs(np.linalg.det(m)) < 1e-12


def dP(u, h=1e-6):
    return (stereo_north_inv((u[0] + h, u[1])) - stereo_north_inv((u[0] - h, u[1]))) / (2 * h)


ARROWS = [(t, c) for c in CS for t in (-1.2, -0.3, 0.6)]
for u in ARROWS:
    assert abs(np.linalg.norm(dP(u)) - 2 / (u[0] ** 2 + u[1] ** 2 + 1)) < 1e-6
X0 = np.array([math.cos(0.5), math.sin(0.5)])
V0 = np.array([-X0[1], X0[0]])
ARC = [math.cos(math.pi * t) * X0 + math.sin(math.pi * t) * V0 for t in np.linspace(0, 1, 41)]
assert all(abs(np.linalg.norm(p) - 1) < 1e-12 for p in ARC)
assert np.allclose(ARC[0], X0) and np.allclose(ARC[-1], -X0)
ALT = ("Two panels. On the left, a sphere covered by circles that all pass through the north pole, with small "
       "arrows along them; the arrows shrink near the pole. On the right, a circle with eight tangent arrows "
       "pointing counterclockwise, and a half-circle arrow just outside it from one point to the opposite point.")


@figure("g4-drc-hairy-ball", size=(FULL, 2.4), panels=2, view=(-60, 20), share=False, alt=ALT)
def hairy(a, b):
    s = Scene(a)
    eye, right, up = s.cam.eye, s.cam.right, s.cam.up
    rim = [math.cos(t) * right + math.sin(t) * up for t in np.linspace(0, 2 * math.pi, 181)]
    a.path(rim, color="ink", width=0.7, closed=True, fill=tint("muted", 0.9))
    for c in CS:
        line = [stereo_north_inv((math.tan(w), c)) for w in np.linspace(-1.55, 1.55, 180)]
        run = []
        for p in line + [-eye]:
            if p @ eye > 0.0:
                run.append(p)
                continue
            if len(run) > 1:
                a.path(run, color="series1", width=0.5)
            run = []
    for u in ARROWS:
        p = stereo_north_inv(u)
        if p @ eye > 0.1:
            a.arrow(p, p + 0.22 * dP(u), color="series2", width=0.7)
    s.dot(NP, color="ink")
    s.draw()
    a.label(NP, "N", pos="above", gap=3, halo=True)
    b.view(-1.7, 1.7, -1.5, 1.5)
    b.circle((0, 0), 1, color="ink", width=0.9)
    for k in range(8):
        t = 2 * math.pi * k / 8 + 0.2
        x = np.array([math.cos(t), math.sin(t)])
        b.arrow(tuple(x), tuple(x + 0.38 * np.array([-x[1], x[0]])), color="series1", width=0.8)
    b.path([tuple(1.22 * p) for p in ARC], color="series2", width=0.9, arrow="->")
    b.point(tuple(X0), label="x", pos="right", color="series2")
    b.point(tuple(-X0), label="-x", pos="above right", color="series2")
