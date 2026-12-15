"""A2, Chapter 12, fig:wedge-opening. The wedge u ^ v of two plane vectors is the parallelogram they span, with a sign.

u = (2, 0.5) and v = (0.7, 1.6). The program computes u ^ v = det[u v] e1 ^ e2 = (2 * 1.6 - 0.5 * 0.7) e1 ^ e2 =
2.85 e1 ^ e2 and checks that v ^ u is the negative. Panel (a) turns from u to v counterclockwise, the positive sense of
e1 ^ e2; panel (b) turns from v to u, clockwise.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

U = np.array([2.0, 0.5])
V = np.array([0.7, 1.6])
UV = U[0] * V[1] - U[1] * V[0]
assert abs(UV - 2.85) < 1e-12
assert abs((V[0] * U[1] - V[1] * U[0]) + UV) < 1e-12


def turn(c, a, b, r=0.55, color="ink"):
    """An arc of radius r from the direction of a to the direction of b, by the shorter way, with a tip at b."""
    t0, t1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
    ts = np.linspace(t0, t1, 40)
    pts = [(r * math.cos(t), r * math.sin(t)) for t in ts]
    c.path(pts, color=color, width=style.CTRL, arrow="->")


ALT = ("Two copies of the parallelogram spanned by u = (2, 0.5) and v = (0.7, 1.6). In the first a curved arrow near "
       "the origin turns counterclockwise from u to v, and the area is marked u wedge v = 2.85 e1 wedge e2. In the "
       "second the curved arrow turns clockwise from v to u, and the mark is v wedge u = -2.85 e1 wedge e2.")


@figure("a2-wedge-opening", size=(FULL, 2.0), panels=2, alt=ALT)
def opening(a, b):
    for c, first, second, text in ((a, U, V, r"u \wedge v = 2.85\, e_1 \wedge e_2"),
                                   (b, V, U, r"v \wedge u = -2.85\, e_1 \wedge e_2")):
        c.segment((-0.3, 0), (3.0, 0), color="muted", width=style.CONSTR)
        c.segment((0, -0.3), (0, 2.3), color="muted", width=style.CONSTR)
        c.polygon([(0, 0), U, U + V, V], fill=tint("accent", 0.8 if c is a else 0.9), color="muted",
                  width=style.CONSTR)
        c.arrow((0, 0), U, label="u", pos="below right")
        c.arrow((0, 0), V, label="v", pos="left")
        turn(c, first, second, color="accent")
        c.label((U + V) / 2, text, pos="center", size="footnotesize")
    a.caption = r"from $u$ to $v$: positive"
    b.caption = r"from $v$ to $u$: negative"
