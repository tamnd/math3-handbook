"""G16, Chapter 6, fig:redu-slice. An orbit of a circle with a slice, and the quotient.

The circle turns the plane without the origin. The slice S is a piece of a ray, and the quotient is the half line of
the distances. The program asserts that the map (g, s) -> gs has an invertible derivative on the slice, and that each
orbit near x meets S once.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R, LOW, HIGH = 1.0, 0.68, 1.32
A = math.radians(35)
turn = lambda t, p: np.array([math.cos(t) * p[0] - math.sin(t) * p[1], math.sin(t) * p[0] + math.cos(t) * p[1]])
ray = lambda r: r * np.array([math.cos(A), math.sin(A)])

e = 1e-6
for r in np.linspace(LOW, HIGH, 9):
    J = np.stack([(turn(e, ray(r)) - turn(-e, ray(r))) / (2 * e), (ray(r + e) - ray(r - e)) / (2 * e)])
    assert math.isclose(abs(np.linalg.det(J)), r, rel_tol=1e-6)
    near = [s for s in np.linspace(LOW, HIGH, 9) if math.isclose(np.hypot(*ray(s)), r)]
    assert len(near) == 1

ALT = ("Two panels. On the left a shaded ring with thin circles in it. A blue circle runs through a dot x, and a thick "
       "orange segment S crosses the ring at x. On the right a horizontal half line with a thick orange part V and a "
       "blue dot pi(x) in it.")


@figure("g16-redu-slice", size=(4.8, 2.2), panels=2, alt=ALT)
def draw(a, b):
    w = np.linspace(0, 2 * math.pi, 145)
    ring = lambda r: np.stack([r * np.cos(w), r * np.sin(w)], axis=-1)
    a.region(ring(HIGH), color="series3", k=0.85)
    a.region(ring(LOW), color="white", k=0)
    for r in (0.84, 1.16):
        a.circle((0, 0), r, color="muted", width=style.GRID)
    for r in (LOW, HIGH):
        a.circle((0, 0), r, color="muted", width=style.CTRL, dash="dashed")
    a.circle((0, 0), R, color="series1", width=1.4)
    a.segment(ray(LOW), ray(HIGH), color="series2", width=2.2)
    a.point(ray(R), color="ink", r=2.2)
    a.label(ray(R), "x", pos="below right")
    a.label(ray(HIGH), "S", pos="above right", color="series2")
    a.label((-R * math.cos(0.5), R * math.sin(0.5)), "Gx", pos="center", color="series1", halo=True)
    a.point((0, 0), color="muted", r=1.6, hollow=True)
    a.view(-1.6, 1.6, -1.45, 1.45)
    b.path([(-1.2, 0), (1.45, 0)], color="ink", width=style.VECTOR, arrow="->")
    b.point((-1.2, 0), color="muted", r=1.6, hollow=True)
    x = lambda r: -1.2 + 1.35 * r
    b.segment((x(LOW), 0), (x(HIGH), 0), color="series2", width=2.2)
    b.point((x(R), 0), color="series1", r=2.4)
    b.label((x(R), 0), r"\pi(x)", pos="below", color="series1")
    b.label((x(HIGH) - 0.1, 0.02), "V", pos="above", color="series2")
    b.view(-1.6, 1.6, -1.45, 1.45)
    a.caption = "an orbit and a slice"
    b.caption = "the quotient"
