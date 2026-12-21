"""G4, Chapter 7, fig:tlie-angle-form.

Two panels. (a) The level lines theta = k pi/6, k = -5, ..., 5, of the angle theta in (-pi, pi) on the plane minus
the closed negative x-axis (the cut, dashed). They are the open rays from 0. At a point p of each ray the covector
d theta_p = (-y dx + x dy)/r^2 is 0 on the direction of the ray, and its norm is 1/r. (b) The graph of theta along
the unit circle, as a function of the arc length s in [0, 2 pi] from (1, 0): theta = s for s < pi and s - 2 pi for
s > pi, with the jump of 2 pi at s = pi, the cut.

The program checks that d theta, from finite differences of atan2, is 0 on the ray direction and has the norm 1/r at
points of the rays away from the cut, and that the jump of theta at the cut is 2 pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def dtheta(p, h=1e-6):
    x, y = p
    return np.array([(math.atan2(y, x + h) - math.atan2(y, x - h)) / (2 * h),
                     (math.atan2(y + h, x) - math.atan2(y - h, x)) / (2 * h)])


KS = range(-5, 6)
for k in KS:
    t = k * math.pi / 6
    d = np.array([math.cos(t), math.sin(t)])
    for r in (0.3, 1.0, 2.0):
        w = dtheta(r * d)
        assert abs(w @ d) < 1e-6 and abs(np.linalg.norm(w) - 1 / r) < 1e-5
JUMP = math.atan2(1e-9, -1) - math.atan2(-1e-9, -1)
assert abs(JUMP - 2 * math.pi) < 1e-8
ALT = ("Two panels. On the left, eleven rays leave the origin at equal angles, and a dashed ray goes to the left "
       "along the negative x-axis; the rays crowd together near the origin. On the right, the graph of a rising "
       "line on an interval, which jumps down by two pi in the middle and rises again.")


@figure("g4-tlie-angle-form", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def angle_form(a, b):
    a.view(-2.3, 2.3, -2.1, 2.1)
    a.segment((-2.2, 0), (0, 0), color="muted", dash="dashed", width=0.8)
    a.circle((0, 0), 1.0, color="light", width=0.5)
    for k in KS:
        t = k * math.pi / 6
        a.segment((0, 0), (2.0 * math.cos(t), 2.0 * math.sin(t)), color="series1", width=0.7)
    for k in (0, 2, -3):
        t = k * math.pi / 6
        a.label((2.05 * math.cos(t), 2.05 * math.sin(t)), {0: r"\theta = 0", 2: r"\pi/3", -3: r"-\pi/2"}[k],
                pos={0: "above", 2: "right", -3: "below"}[k], size="footnotesize")
    a.point((0, 0), r=1.4)
    b.axes(0, 2 * math.pi + 0.4, -math.pi, math.pi, xlabel="s", ylabel=r"\theta", xticks=(math.pi, 2 * math.pi),
           yticks=(-math.pi, math.pi), xticklabels=(r"\pi", ""), yticklabels=(r"-\pi", r"\pi"), halo=True)
    b.path([(0, 0), (math.pi, math.pi)], color="series1", width=1.0)
    b.path([(math.pi, -math.pi), (2 * math.pi, 0)], color="series1", width=1.0)
    b.label((2 * math.pi, 0), r"2\pi", pos="above", gap=3.0, size="footnotesize")
    b.point((math.pi, math.pi), hollow=True, r=1.6)
    b.point((math.pi, -math.pi), hollow=True, r=1.6)
    b.segment((math.pi, -math.pi), (math.pi, math.pi), color="muted", dash="dashed", width=0.5)
