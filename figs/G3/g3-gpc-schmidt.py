"""G3, Chapter 2, fig:gpc-schmidt.

Schmidt's comparison circle in the proof of thm:gpc-isoperimetric. The curve beta is the polar curve
r = 1 + 0.18 cos 2t + 0.12 sin 3t, shifted so that its first coordinate runs from -r to r. The circle of radius r about
the origin touches the same two vertical lines. For one parameter value the figure marks beta(s) and the circle point
alpha-bar(s) with the same first coordinate: on the upper half, since at that value beta runs from right to left.

The method: the program finds the extreme first coordinates on a fine grid, checks that they are -r and r after the
shift, and checks that at the marked parameter the first coordinate decreases (beta runs from right to left).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def beta0(t):
    r = 1 + 0.18 * math.cos(2 * t) + 0.12 * math.sin(3 * t)
    return np.array([r * math.cos(t), r * math.sin(t)])


TS = np.linspace(0, 2 * math.pi, 20001)
P0 = np.array([beta0(t) for t in TS])
XMIN, XMAX = P0[:, 0].min(), P0[:, 0].max()
SHIFT = np.array([-(XMIN + XMAX) / 2, 0.0])
R = (XMAX - XMIN) / 2
PTS = P0 + SHIFT
assert abs(PTS[:, 0].min() + R) < 1e-12 and abs(PTS[:, 0].max() - R) < 1e-12
I_RIGHT, I_LEFT = int(PTS[:, 0].argmax()), int(PTS[:, 0].argmin())
assert I_RIGHT < I_LEFT  # from the right line to the left line first, counterclockwise
T_MARK = 1.1
I_MARK = int(np.searchsorted(TS, T_MARK))
assert I_RIGHT < I_MARK < I_LEFT and PTS[I_MARK + 1, 0] < PTS[I_MARK, 0]
BX = PTS[I_MARK]
AX = np.array([BX[0], math.sqrt(R * R - BX[0] ** 2)])
ALT = ("A closed wavy curve between two vertical dashed lines, touching each line once. A circle of the same width "
       "touches the same lines. A vertical dashed segment joins a point of the curve to the point of the upper half "
       "circle with the same first coordinate.")


@figure("g3-gpc-schmidt", size=(FULL * 0.7, 2.9), alt=ALT)
def schmidt(c):
    c.view(-1.75, 1.75, -1.55, 1.6)
    for x in (-R, R):
        c.segment((x, -1.45), (x, 1.45), color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), R, color="accent", width=0.9)
    c.path(PTS[::20], color="ink", width=1.2, closed=True)
    c.segment(BX, AX, color="muted", width=0.5, dash="dashed")
    c.point(BX, r"\boldsymbol{\beta}(s)", pos="below left")
    c.point(AX, r"\bar{\boldsymbol{\alpha}}(s)", pos="above left", color="accent")
    c.point(PTS[I_RIGHT], None)
    c.point(PTS[I_LEFT], None)
    c.label((R, -1.45), r"x = r", pos="right", size="small")
    c.label((-R, -1.45), r"x = -r", pos="left", size="small")
