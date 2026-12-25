"""N4, Chapter 10, fig:lyap-definitions. Stable, asymptotically stable, and attracting but unstable.

(a) The center x1' = x2, x2' = -4 x1: the orbits are the ellipses 4 x1^2 + x2^2 = const, so a start in the disk of
radius delta = eps/2 stays in the disk of radius eps. (b) The focus x1' = -x1/4 + x2, x2' = -x1 - x2/4: the orbit from
a point of the delta disk stays in the eps disk and tends to 0. (c) The field r' = r (1 - r), theta' = sin^2(theta/2)
in polar form: every orbit except the origin tends to the equilibrium (1, 0), but the orbit from the angle 0.25 on
the unit circle runs round the circle and leaves the disk of radius 1/2 about (1, 0). The program checks these
statements on the computed orbits.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, linear_orbit, rk4

from mhb.figlib import FULL, figure, style

EPS, DELTA = 1.0, 0.5
C = np.array([[0.0, 1.0], [-4.0, 0.0]])
F = np.array([[-0.25, 1.0], [-1.0, -0.25]])
OC = linear_orbit(C, (0.45, 0.0), 0.0, math.pi, 400)
OF = linear_orbit(F, (0.1, 0.45), 0.0, 30.0, 1500)
assert np.hypot(*OC.T).max() < EPS and abs(np.hypot(*OC.T).max() - 0.9) < 1e-6
assert np.hypot(*OF.T).max() < EPS and np.hypot(*OF[-1]) < 1e-3


def polar(t, z):
    r, th = z
    return [r * (1 - r), math.sin(th / 2) ** 2]


def cart(z):
    return np.column_stack([z[:, 0] * np.cos(z[:, 1]), z[:, 0] * np.sin(z[:, 1])])


STARTS = [(1.0, 0.25), (0.25, 1.2), (1.7, 3.6), (0.4, 4.4)]
ORB = [cart(rk4(polar, s, 0.0, 400.0, 8000)[1]) for s in STARTS]
for o in ORB:
    assert math.dist(o[-1], (1.0, 0.0)) < 0.05
RUN = ORB[0]
assert math.dist(RUN[0], (1, 0)) < 0.25 and max(math.dist(p, (1, 0)) for p in RUN) > 1.99

ALT = ("Three square panels, each with a shaded disk about an equilibrium. In the first two the disk has radius "
       "delta and lies inside a dashed circle of radius eps. Left: an ellipse that starts in the small disk and "
       "stays inside the dashed circle. Middle: a spiral that starts in the small disk and winds into the centre. "
       "Right: the unit circle with the equilibrium at its right end; a curve starts close to it, runs once around "
       "the circle and returns, and other curves approach the circle from inside and outside.")
H_IN = 1.9


@figure("n4-lyap-definitions", size=(FULL, H_IN), panels=3, alt=ALT)
def definitions(a, b, c):
    for k, (cv, orb, cap) in enumerate(((a, OC, "stable"), (b, OF, "asymptotically stable"))):
        frame(cv, -1.15, 1.15, -1.15, 1.15)
        cv.region([(DELTA * math.cos(s), DELTA * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 120)],
                  color="accent")
        cv.circle((0, 0), EPS, color="muted", dash="dashed", width=style.CTRL)
        draw_orbit(cv, orb, (-1.15, 1.15, -1.15, 1.15), at=0.3 if k == 0 else 0.08, width=style.CTRL)
        cv.point(tuple(orb[0]), r=1.6)
        cv.point((0, 0), r=2.0)
        cv.label((EPS * 0.71, EPS * 0.71), r"\varepsilon", pos="above right", color="muted", size="footnotesize")
        cv.label((-DELTA * 0.71, -DELTA * 0.71), r"\delta", pos="below left", color="accent", size="footnotesize")
        cv.caption = cap
    box = (-1.9, 1.9, -1.9, 1.9)
    frame(c, *box)
    c.region([(1 + 0.5 * math.cos(s), 0.5 * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 120)],
             color="accent")
    c.circle((0, 0), 1.0, color="muted", width=style.GRID)
    for k, o in enumerate(ORB):
        draw_orbit(c, o, box, at=0.3 if k == 0 else 0.15, width=style.CTRL if k == 0 else style.VECTOR)
    c.point((1.0, 0.0), r=2.0)
    c.point(tuple(RUN[0]), r=1.6)
    c.point((0, 0), hollow=True, r=2.0)
    c.caption = "attracting, not stable"
