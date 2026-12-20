"""G4, Chapter 10, fig:drc-opening.

Three panels of closed forms that are not exact. (a) The unit circle with sixteen ticks at equal steps of the
angle, the picture of d theta, and its integral 2 pi. (b) The torus torus(u, v) of g4kit, with theta = u and
phi = v, and the loops a (v = pi/2, u runs) and b (u fixed, v runs). (c) The unit sphere with the inverse square
field x/|x|^3 drawn at a few points of the front.

The program checks by sums over 2000 steps that the integral of d theta over the circle is 2 pi, that d theta and
d phi have the integrals 2 pi and 0 over a and 0 and 2 pi over b, and that the flux of x/|x|^3 through the spheres
of radius 1 and 2 is 4 pi, by the midpoint rule in the angles.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, torus
from mhb.figlib import FULL, figure

TWO_PI = 2 * math.pi
N = 2000
TS = np.linspace(0, TWO_PI, N + 1)
assert abs(np.sum(np.diff(TS)) - TWO_PI) < 1e-12
LOOP_A = [(t, math.pi / 2) for t in TS]
U_B = -1.0
LOOP_B = [(U_B, t) for t in TS]
for loop, want in ((LOOP_A, (TWO_PI, 0)), (LOOP_B, (0, TWO_PI))):
    du = sum(q[0] - p[0] for p, q in zip(loop[:-1], loop[1:]))
    dv = sum(q[1] - p[1] for p, q in zip(loop[:-1], loop[1:]))
    assert abs(du - want[0]) < 1e-9 and abs(dv - want[1]) < 1e-9


def flux(r, m=200):
    """The flux of x/|x|^3 through the sphere of radius r: the field is normal with size 1/r^2."""
    total = 0.0
    for i in range(m):
        v = -math.pi / 2 + (i + 0.5) * math.pi / m
        total += (1 / r**2) * r**2 * math.cos(v) * (math.pi / m) * TWO_PI
    return total


assert abs(flux(1.0) - 4 * math.pi) < 1e-3 and abs(flux(2.0) - 4 * math.pi) < 1e-3

TOR = grid(torus, 0, TWO_PI, 0, TWO_PI, 36, 14)


def hidden(p, eye, a=2.0, b=0.75):
    """True when the ray from p toward the eye enters the solid torus, so that p is hidden."""
    c = a * np.array([p[0], p[1], 0.0]) / math.hypot(p[0], p[1])
    q = p + 0.02 * (p - c) / b
    for s in np.linspace(0.02, 6.0, 300):
        x = q + s * eye
        if (math.hypot(x[0], x[1]) - a) ** 2 + x[2] ** 2 < b * b:
            return True
    return False


def loop_on_top(ax, eye, pts, **style):
    """Draw the visible runs of a loop on the torus, each as one path, after the surface."""
    run = []
    for p in pts:
        if hidden(p, eye):
            if len(run) > 1:
                ax.path(run, **style)
            run = []
        else:
            run.append(p)
    if len(run) > 1:
        ax.path(run, **style)
SPH = grid(sphere, 0, TWO_PI, -math.pi / 2, math.pi / 2, 24, 12)
SPTS = [sphere(u, v) for u, v in [(-2.1, 0.3), (0.0, 0.3), (-1.6, 1.1), (-0.4, 1.1), (-2.0, -0.25), (-0.1, -0.25)]]
ALT = ("Three panels. On the left, a circle with sixteen evenly spaced ticks and the words integral of d theta "
       "equals 2 pi. In the middle, a torus with one loop around the hole, labelled a, and one loop around the "
       "tube, labelled b. On the right, a sphere with arrows pointing straight out from its front.")


@figure("g4-drc-opening", size=(FULL, 2.1), panels=3, ratios=(1, 1.4, 1), view=(-60, 30), share=False, alt=ALT)
def opening(a, b, c):
    a.view(-1.6, 1.6, -1.6, 1.6)
    a.circle((0, 0), 1, color="ink", width=0.9)
    for k in range(16):
        t = TWO_PI * k / 16
        a.segment((0.88 * math.cos(t), 0.88 * math.sin(t)), (1.12 * math.cos(t), 1.12 * math.sin(t)),
                  color="series1", width=0.8)
    a.arc((0, 0), 1.3, 20, 70, color="series1", width=0.8, arrow="->")
    a.label((1.3 * math.cos(0.8), 1.3 * math.sin(0.8)), r"d\theta", pos="above right", color="series1")
    a.label((0, 0), r"\textstyle\int_{S^1} d\theta = 2\pi", pos="center", size="footnotesize")
    s = Scene(b)
    s.surface(TOR, color="muted", edge="muted", width=0.05, k=(0.6, 0.9))
    s.draw()
    loop_on_top(b, s.cam.eye, [torus(u, v) for u, v in LOOP_A[::20]], color="series1", width=1.1)
    loop_on_top(b, s.cam.eye, [torus(u, v) for u, v in LOOP_B[::20]], color="series2", width=1.1)
    b.label(np.array([2.42 * math.cos(-2.2), 2.42 * math.sin(-2.2), 0.62]), "a", pos="center", color="series1")
    b.label(torus(U_B, -0.6), "b", pos="below right", color="series2")
    s = Scene(c)
    s.surface(SPH, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    for p in SPTS:
        if p @ s.cam.eye > 0.1:
            s.arrow(p, 1.5 * p, bias=0.2, color="series1", width=0.8)
    s.draw()
    c.text(np.array([0.0, 0.0, -1.05]), r"flux $4\pi$", pos="below", size="footnotesize", gap=6)
