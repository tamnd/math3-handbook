"""G8, Chapter 7, fig:svar-corner.

(a) On the unit sphere the geodesic of the length 4 from p, which passes -p, and another half great circle from p to -p at the
angle 0.5. The short cut is the arc between the points at the distance D = 0.6 before -p on the second half circle and after -p on
the first geodesic. (b) The same corner in the coordinates t along the geodesic and h across it, (t, h) -> cos h c(t) + sin h N.

The program checks the lengths: pi - 0.6 = 2.542 on the half circle, 1.158 for the short cut, 4 - pi - 0.6 = 0.258 at the end, in
all 3.957 to 3.958, which is less than 4.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, sphere
from g8svarkit import draw_curve
from mhb.figlib import FULL, figure

L, TURN, D = 4.0, 0.5, 0.6
P = np.array([0.0, -1.0, 0.0])
TILT = math.radians(-14)
U = np.array([math.cos(TILT), 0.0, math.sin(TILT)])
N = np.cross(P, U)
N = N if N[2] > 0 else -N


def ray(t, turn=0.0):
    """The point at the time t on the geodesic from P that makes the angle turn with U."""
    return math.cos(t) * P + math.sin(t) * (math.cos(turn) * U + math.sin(turn) * N)


A, B = ray(math.pi - D, TURN), ray(math.pi + D)
CUT = math.acos(A @ B)
assert abs(math.cos(CUT) - (math.cos(D) ** 2 - math.sin(D) ** 2 * math.cos(TURN))) < 1e-12
assert (f"{math.pi - D:.3f}", f"{CUT:.3f}", f"{L - math.pi - D:.3f}") == ("2.542", "1.158", "0.258")
assert math.pi - D + CUT + L - math.pi - D < 3.958


def chord(s):
    """The point at the distance s from A on the short cut."""
    return (math.sin(CUT - s) * A + math.sin(s) * B) / math.sin(CUT)


def flat(q):
    """The coordinates (t, h) of the point q."""
    return math.atan2(q @ U, q @ P) % (2 * math.pi), math.asin(q @ N)


ALT = ("On the left a sphere with a thick curve from a point on the left past the opposite point on the right, and a dashed curve "
       "that joins the two points higher up. A short arc cuts off the corner. On the right the corner enlarged: a dashed line comes "
       "down to a horizontal line, and a third line cuts the corner off.")


@figure("g8-svar-corner", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.35), share=False, view=(27, 24), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    eye = np.array(s.cam.eye)
    draw_curve(a, [ray(t) for t in np.linspace(0, L, 121)], eye, color="ink", width=1.5)
    draw_curve(a, [ray(t, TURN) for t in np.linspace(0, math.pi, 97)], eye, color="series1", width=1.2, dash="dashed")
    draw_curve(a, [chord(t) for t in np.linspace(0, CUT, 41)], eye, color="series2", width=1.5)
    a.point(P, "p", pos="above", r=1.7)
    a.point(-P, "-p", pos="below right", r=1.7)
    b.path([(2.0, 0), (L, 0)], color="ink", width=1.5)
    line = [flat(ray(t, TURN)) for t in np.linspace(2.0, math.pi, 60)]
    b.path(line, color="series1", width=1.2, dash="dashed")
    b.path([flat(chord(t)) for t in np.linspace(0, CUT, 41)], color="series2", width=1.5)
    for q, text, pos in ((-P, "-p", "below"), (ray(L), r"\gamma(4)", "below"), (B, "", "below"), (A, "", "above")):
        b.point(flat(q), text or None, pos=pos, r=1.7)
    b.label((2.05, 0), r"\gamma", pos="below", gap=4)
    m = flat(ray(2.25, TURN))
    b.label(m, r"\pi - 0.6 = 2.542", pos="above right", size="footnotesize", color="series1", gap=2)
    b.label(flat(chord(CUT * 0.5)), "1.158", pos="above right", size="footnotesize", color="series2", gap=3)
    b.label((math.pi + D + 0.129, 0), "0.258", pos="above", size="footnotesize", gap=4)
