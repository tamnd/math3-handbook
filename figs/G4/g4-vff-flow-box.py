"""G4, Chapter 5, fig:vff-flow-box.

Two panels. (a) The rotation field X = (-y, x) of the plane near the regular point p = (1, 0), with its integral
curves, which are arcs of circles, and the image of the rectangle |t| <= 0.6, |s - 1| <= 0.4 under the map
psi(t, s) = theta_t(s, 0) = (s cos t, s sin t). (b) The rectangle itself, where the field becomes d/dt and its
integral curves become the horizontal lines s = const. The map psi of the flow box theorem carries (b) onto the
curved box of (a).

The program checks that d psi / dt = X(psi) by a central difference, and that the Jacobian determinant of psi in the
order (s, t), which is s, is positive on the rectangle, so that psi is a diffeomorphism onto its image there.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def psi(t, s):
    return np.array([s * math.cos(t), s * math.sin(t)])


def X(p):
    return np.array([-p[1], p[0]])


TS = np.linspace(-0.6, 0.6, 7)
SS = np.linspace(0.6, 1.4, 5)
for t in TS:
    for s in SS:
        d = (psi(t + 1e-6, s) - psi(t - 1e-6, s)) / 2e-6
        assert np.linalg.norm(d - X(psi(t, s))) < 1e-8
        J = np.column_stack([(psi(t, s + 1e-6) - psi(t, s - 1e-6)) / 2e-6, d])
        assert abs(np.linalg.det(J) - s) < 1e-6 and s > 0
ALT = ("Two panels. On the left, a curved box between two circular arcs about the origin, crossed by arcs of "
       "circles with arrows that turn counterclockwise, and by straight rays from the origin. On the right, a "
       "rectangle crossed by horizontal lines with arrows pointing right, and by vertical lines.")


@figure("g4-vff-flow-box", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def flow_box(a, b):
    a.view(-0.2, 1.65, -1.05, 1.05)
    for s in SS:
        a.path([psi(t, s) for t in np.linspace(-0.6, 0.6, 60)], color="series1", width=0.8)
        for t in TS[::2]:
            q = psi(t, s)
            a.arrow(q, q + 0.15 * X(q) / s, color="series1", width=0.8)
    for t in TS:
        a.path([psi(t, s) for s in np.linspace(0.6, 1.4, 20)], color="muted", width=0.5)
    a.point((1, 0), "p", pos="below right")
    a.point((0, 0), r=1.2)
    a.label((0, 0), "0", pos="left", size="footnotesize")
    b.view(-0.85, 0.95, 0.45, 1.55)
    for s in SS:
        b.segment((-0.6, s), (0.6, s), color="series1", width=0.8)
        for t in TS[::2]:
            b.arrow((t, s), (t + 0.15, s), color="series1", width=0.8)
    for t in TS:
        b.segment((t, 0.6), (t, 1.4), color="muted", width=0.5)
    b.point((0, 1), r=1.7)
    b.label((0.62, 0.6), "t", pos="below right", size="footnotesize")
    b.label((-0.62, 1.4), "s", pos="above left", size="footnotesize")
