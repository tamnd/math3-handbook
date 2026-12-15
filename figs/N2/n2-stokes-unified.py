"""N2, Chapter 16, fig:df-stokes-unified.

Four panels in a row. (1) A curve with its end points a (sign -) and b (sign +). (2) A shaded plane region with its
boundary curve, oriented counterclockwise. (3) A surface in space, a cap over an ellipse, with its edge oriented. (4) A
solid ball with its boundary sphere and outward normal arrows. Under each panel stands the form that is integrated
over the boundary: a function f, the 1-form P dx + Q dy, a work form and a flux form.

The method: plain drawing in the plane, with the surface and the ball drawn in a simple oblique view: the cap is the
upper half of the unit sphere, projected by (x, y, z) -> (x, 0.35 y + z). The program checks that
the projected edge of the cap is a closed curve traversed counterclockwise (positive shoelace area), the direction
that the normal pointing up induces, and that the boundary curve of panel (2) also has positive shoelace area.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def proj(x, y, z):
    return (x, 0.35 * y + z)


def area(pts):
    return 0.5 * sum(pts[k][0] * pts[k - 1][1] * -1 + pts[k - 1][0] * pts[k][1] for k in range(len(pts)))


TT = np.linspace(0, 2 * math.pi, 120, endpoint=False)
EDGE = [proj(math.cos(t), math.sin(t), 0.0) for t in TT]
assert area(EDGE) > 0
BLOB = [((1 + 0.25 * math.cos(3 * t)) * math.cos(t), (0.8 + 0.15 * math.sin(2 * t)) * math.sin(t)) for t in TT]
assert area(BLOB) > 0
CURVE = [(-1 + 2 * s, 0.35 * math.sin(math.pi * s * 1.5)) for s in np.linspace(0, 1, 60)]
ALT = ("Four small pictures in a row. First: a curve from a point a, marked minus, to a point b, marked plus; under "
       "it, omega equals f. Second: a shaded plane region whose boundary curve carries an arrow counterclockwise; "
       "under it, omega equals P dx plus Q dy. Third: a dome over an ellipse in space, with an arrow along its edge; "
       "under it, the work form. Fourth: a ball with a dashed equator and three outward arrows; under it, the flux "
       "form.")


@figure("n2-stokes-unified", size=(FULL, 1.6), panels=4, cols=4, share=False, alt=ALT)
def stokes_unified(c1, c2, c3, c4):
    c1.curve(CURVE, color="accent")
    c1.point(CURVE[0], r"a, \ -", pos="below")
    c1.point(CURVE[-1], r"b, \ +", pos="below")
    c1.caption = r"$\omega = f$"
    c2.region(BLOB, color="accent", edge="accent")
    c2.arrow(BLOB[8], BLOB[10], color="accent", width=1.1)
    c2.caption = r"$\omega = P \, dx + Q \, dy$"
    cap = []
    for t in np.linspace(0, math.pi, 40):
        cap.append(proj(math.cos(t), 0.0, math.sin(t)))
    c3.region(EDGE, color="accent", k=0.9)
    c3.path(cap, color="muted", width=0.6)
    c3.path([proj(0.0, math.cos(t), math.sin(t)) for t in np.linspace(0, math.pi, 40)], color="muted", width=0.4,
            dash="dashed")
    c3.path(EDGE, color="accent", width=1.1, closed=True)
    c3.arrow(EDGE[25], EDGE[28], color="accent", width=1.1)
    c3.caption = "a work form"
    c4.circle((0, 0), 1.0, color="accent", width=1.1, fill=None)
    c4.region([(math.cos(t), math.sin(t)) for t in TT], color="accent", k=0.9)
    c4.path([(math.cos(t), 0.3 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 40)], color="muted",
            width=0.5)
    c4.path([(math.cos(t), 0.3 * math.sin(t)) for t in np.linspace(0, math.pi, 40)], color="muted", width=0.5,
            dash="dashed")
    for a in (40, 150, 280):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c4.arrow(u, (1.45 * u[0], 1.45 * u[1]), color="ink", width=0.8)
    c4.caption = "a flux form"
