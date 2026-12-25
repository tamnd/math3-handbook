"""G4, Chapter 1, fig:smf-so3-ball.

The closed ball of radius pi as a picture of SO(3): the point t n with 0 <= t <= pi and |n| = 1 is the rotation by
the angle t about the axis n, and 0 is the identity. Three rotations are marked: the rotation by pi/2 about e_3, the
rotation by 2 pi/3 about (1, 1, 1)/sqrt 3, which permutes the coordinate axes, and the rotation by pi about e_1, a
boundary point glued to its antipode -pi e_1.

The program checks the three matrices by the formula of Rodrigues: the second sends e_1 to e_2, e_2 to e_3 and e_3 to
e_1, and the third agrees with the rotation by pi about -e_1. It also checks the inverse map: the angle is
arccos((tr R - 1)/2) and the axis comes from R - R^T when the angle is below pi.
"""

import math

import numpy as np

from g4kit import Scene, rotation
from mhb.figlib import FULL, figure

E = np.eye(3)
n2 = np.ones(3) / math.sqrt(3)
R1, R2, R3 = rotation(E[2], math.pi / 2), rotation(n2, 2 * math.pi / 3), rotation(E[0], math.pi)
assert np.allclose(R1 @ E[0], E[1], atol=1e-12)
assert np.allclose(R2 @ E[0], E[1]) and np.allclose(R2 @ E[1], E[2]) and np.allclose(R2 @ E[2], E[0])
assert np.allclose(R3, rotation(-E[0], math.pi)) and np.allclose(R3, np.diag([1, -1, -1]))
rng = np.random.default_rng(6)
for _ in range(200):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    t = rng.uniform(0.01, math.pi - 0.01)
    R = rotation(n, t)
    tt = math.acos((np.trace(R) - 1) / 2)
    w = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * math.sin(tt))
    assert abs(tt - t) < 1e-9 and np.allclose(w, n, atol=1e-9)

PTS = [(math.pi / 2 * E[2], r"R_1", "series1", "right"), (2 * math.pi / 3 * n2, r"R_2", "series2", "above right"),
       (math.pi * E[0], r"R_3", "series3", "below")]
ALT = ("A ball drawn as a circle with an equator, its radius marked pi. From the centre, labelled I, three arrows go "
       "to three marked points: R 1 straight up at half the radius, R 2 up and to the right at two thirds of the "
       "radius, and R 3 on the boundary sphere. A dashed diameter joins R 3 to the opposite boundary point, which "
       "carries the same label, since both are the rotation by pi about the first axis.")


@figure("g4-smf-so3-ball", size=(3.6, 2.6), view=(-50, 18), alt=ALT)
def ball(ax):
    s = Scene(ax)
    ts = np.linspace(0, 2 * math.pi, 121)
    s.curve([(math.pi * math.cos(t), math.pi * math.sin(t), 0) for t in ts], color="muted", width=0.5, dash="dashed")
    cam = ax.camera
    ax.path([math.pi * (math.cos(t) * cam.right + math.sin(t) * cam.up) for t in ts], color="ink", width=0.9)
    for p, lab, col, pos in PTS:
        s.arrow((0, 0, 0), p, color=col, width=0.9)
    s.curve([math.pi * E[0], -math.pi * E[0]], color="series3", width=0.5, dash="dashed")
    s.dot(-math.pi * E[0], r=0.1, color="series3")
    s.dot(math.pi * E[0], r=0.1, color="series3")
    s.dot((0, 0, 0), r=0.08)
    s.draw()
    for p, lab, col, pos in PTS:
        ax.label(p, lab, pos=pos, color=col)
    ax.label(-math.pi * E[0], r"R_3", pos="above", color="series3")
    ax.label((0, 0, 0), "I", pos="below left")
    ax.label(math.pi * cam.right * 0.98, r"\pi", pos="right")
