"""G4, Chapter 11, fig:frb-parking.

Parallel parking with t = 0.8. The moves drive t, steer t, drive -t, steer -t take (x, y, phi) = 0 through
(t, 0, 0), (t, 0, t), (t - t cos t, -t sin t, t) to (t(1 - cos t), -t sin t, 0). (a) The car in the plane, a
rectangle with the rear axle at (x, y), at the start, after each move, and the path of the rear axle; the start is
drawn in ink and the end in a colour. (b) The path in the space (x, y, phi), with small squares of the planes
spanned by V and S at the five corners.

The program composes the exact flows and checks the end point against the formula of the text, that the end has
the heading 0, and that t sin t is about 0.57 and t(1 - cos t) about 0.24. It also checks that each square is
killed by the form sin(phi) dx - cos(phi) dy.
"""

import math

import numpy as np

from g4kit import Scene, patch
from mhb.figlib import FULL, figure

T = 0.8


def drive(p, s):
    return np.array([p[0] + s * math.cos(p[2]), p[1] + s * math.sin(p[2]), p[2]])


def steer(p, s):
    return np.array([p[0], p[1], p[2] + s])


STATES = [np.zeros(3)]
for move, s in ((drive, T), (steer, T), (drive, -T), (steer, -T)):
    STATES.append(move(STATES[-1], s))
END = STATES[-1]
assert np.allclose(END, (T * (1 - math.cos(T)), -T * math.sin(T), 0.0), atol=1e-15)
assert abs(T * math.sin(T) - 0.57) < 0.01 and abs(T * (1 - math.cos(T)) - 0.24) < 0.01
SQUARES = []
for p in STATES:
    V = np.array([math.cos(p[2]), math.sin(p[2]), 0.0])
    S = np.array([0.0, 0.0, 1.0])
    th = np.array([math.sin(p[2]), -math.cos(p[2]), 0.0])
    assert abs(th @ V) < 1e-15 and abs(th @ S) < 1e-15
    SQUARES.append((p, V, S))
CAR_L, CAR_W = 0.5, 0.26


def car(p):
    """The outline of the car with the rear axle at (p[0], p[1]) and the heading p[2], and its front mark."""
    f = np.array([math.cos(p[2]), math.sin(p[2])])
    n = np.array([-f[1], f[0]])
    c = p[:2] - 0.08 * f
    pts = [c - CAR_W / 2 * n, c + CAR_L * f - CAR_W / 2 * n, c + CAR_L * f + CAR_W / 2 * n, c + CAR_W / 2 * n]
    return pts, (c + 0.8 * CAR_L * f - CAR_W / 2 * n, c + 0.8 * CAR_L * f + CAR_W / 2 * n)


ALT = ("Two panels. On the left, five outlines of a small car seen from above: the car drives forward, turns in "
       "place, backs up at an angle, and turns back, ending parallel to the start and shifted to its right. On "
       "the right, the same moves as a path of four segments in a box with axes x, y and phi, with small tilted "
       "tiles at the corners.")


@figure("g4-frb-parking", size=(FULL, 2.4), panels=2, view=(-30, 28), share=False, alt=ALT)
def parking(a, b):
    a.view(-0.5, 1.6, -1.0, 0.75)
    a.path([(-0.45, 0.2), (1.5, 0.2)], color="light", width=0.5)
    a.path([(-0.45, -0.75), (1.5, -0.75)], color="light", width=0.5)
    for i, p in enumerate(STATES):
        pts, mark = car(p)
        col = "ink" if i == 0 else ("series2" if i == 4 else "muted")
        w = 0.8 if i in (0, 4) else 0.5
        dash = "solid" if i in (0, 4) else "dashed"
        a.path(pts, color=col, width=w, closed=True, dash=dash)
        a.path(list(mark), color=col, width=w)
    a.path([STATES[0][:2], STATES[1][:2]], color="series1", width=1.0, arrow="->")
    a.path([STATES[2][:2], STATES[3][:2]], color="series1", width=1.0, arrow="->")
    a.point(STATES[0][:2], r=1.3)
    a.point(END[:2], r=1.3, color="series2")
    a.label(STATES[0][:2] - (0.08, 0), "0", pos="left", size="footnotesize")
    a.label(END[:2] - (0.08, 0), r"(0.24, -0.57)", pos="left", color="series2", size="footnotesize", halo=True)
    s = Scene(b)
    for p, V, S in SQUARES:
        s.surface(patch(p, V, S, 0.08, n=1), color="series3", edge="series3", width=0.4, k=(0.5, 0.7))
    for i in range(4):
        s.arrow(STATES[i], STATES[i + 1], color="series1", width=1.0, bias=0.2)
    s.arrow(STATES[0], END, color="series2", width=0.8, bias=0.2, dash="dashed")
    o = np.array([0.1, -1.1, 0.0])
    for k, name in enumerate(("x", "y", r"\varphi")):
        e = np.zeros(3)
        e[k] = 0.35
        s.arrow(o, o + e, color="muted", width=0.5)
        b.label(o + 1.3 * e, name, pos="center", color="muted", size="footnotesize")
    s.draw()
    names = ("V", "S", "-V", "-S")
    pos = ("below", "right", "above", "left")
    for i in range(4):
        b.label((STATES[i] + STATES[i + 1]) / 2, names[i], pos=pos[i], color="series1", size="footnotesize")
