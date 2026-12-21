"""G5, Chapter 11, fig:pdual-orientation-cover. A local orientation that comes back reversed on the Moebius band.

The band is the strip [0, 4] x [-0.7, 0.7] with (0, t) glued to (4, -t): the left end carries an arrow up and the
right end an arrow down. The middle circle is the dashed line t = 0. The point x = (0.6, 0) carries the local
orientation mu_x, a small counterclockwise circle of radius 0.22 in ink. Copies of it at s = 1.8, 2.65 and 3.5
are still counterclockwise. The gluing (s, t) -> (s - 4, -t) is a reflection in t, so the copy at s = 4.6, which is
x again, turns clockwise: the accent circle of radius 0.34 at x. The program checks that the gluing map has
determinant -1, so that it reverses the sense, and that the circles stay inside the strip.
"""

import numpy as np

from mhb.figlib import FULL, figure

L, Hh = 4.0, 0.7
GLUE = np.array([[1, 0], [0, -1]])
assert round(np.linalg.det(GLUE)) == -1
X = np.array([0.6, 0.0])
COPIES = [1.8, 2.65, 3.5]
r, R = 0.22, 0.34
assert R < Hh and all(0 < s - r and s + r < L for s in COPIES) and X[0] - R > 0

ALT = ("A long rectangle whose left side has an arrow pointing up and whose right side an arrow pointing down, so "
       "that the ends are glued with a half turn into a Moebius band. A dashed line runs along the middle. At the "
       "point x near the left end a small circle turns counterclockwise and is labelled mu x. Copies of it further "
       "right still turn counterclockwise. A larger circle at x in the accent colour turns clockwise and is "
       "labelled minus mu x: the orientation that comes back after one trip round the band.")


def turn(c, p, rad, ccw, col, w):
    if ccw:
        c.arc(p, rad, 30, 330, color=col, width=w, arrow="->")
    else:
        c.arc(p, rad, 30, 330, color=col, width=w, arrow="<-")


@figure("g5-pdual-orientation-cover", size=(FULL * 0.85, 1.45), alt=ALT)
def plot(c):
    c.region([(0, -Hh), (L, -Hh), (L, Hh), (0, Hh)], color="accent", k=0.9)
    c.segment((0, Hh), (L, Hh), color="ink", width=0.9)
    c.segment((0, -Hh), (L, -Hh), color="ink", width=0.9)
    c.arrow((0, -Hh), (0, Hh), color="ink", width=0.9)
    c.arrow((L, Hh), (L, -Hh), color="ink", width=0.9)
    c.segment((0, 0), (L, 0), color="muted", width=0.7, dash="dashed")
    c.arrow((0.9, -0.5), (3.1, -0.5), color="muted", width=0.7)
    turn(c, X, r, True, "ink", 1.0)
    turn(c, X, R, False, "accent", 1.2)
    for s in COPIES:
        turn(c, (s, 0), r, True, "muted", 0.8)
    c.point(X, r=1.5)
    c.label(X + np.array([0, -R]), "x", pos="below", size="footnotesize", gap=1.5)
    c.label(X + np.array([R, 0.17]), r"\mu_x", pos="right", size="footnotesize", gap=1.5)
    c.label(X + np.array([R, -0.17]), r"-\mu_x", pos="right", size="footnotesize", color="accent", gap=1.5)
    c.view(-0.3, L + 0.3, -0.85, 0.85)
