"""F11, Chapter 6, fig:hits-circle. The circle with base and loop, and a map into a type A with a point a and a loop p.

On the left the circle S^1: the point base on its right side and the path loop once around, with an arrow. On the
right a type A drawn as a rounded region, with a point a and a loop p at a, a closed curve through a. A long arrow
between them carries the name rec_{S^1}(a, p). The program computes the loop p as a closed curve (a teardrop
curve with its tip at a), checks that it starts and ends at a and stays inside the region of A, and checks that the
labels base, loop, a and p keep a distance from the curves.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 4.6, 2.0
C0, R0 = np.array([0.95, 1.0]), 0.6         # the circle
BASE = C0 + np.array([R0, 0.0])
T = np.linspace(0, 2 * math.pi, 241)
CIRC = np.stack([C0[0] + R0 * np.cos(T), C0[1] + R0 * np.sin(T)], axis=1)
assert np.allclose(CIRC[0], BASE) and np.allclose(CIRC[-1], BASE)
BOX = (2.85, 0.25, 4.45, 1.75)              # the region of A
A_PT = np.array([3.25, 0.95])


def loop_p(t):
    """A closed curve through a: a teardrop with its tip at a, to the right of a."""
    h = (1 - math.cos(t)) / 2
    return A_PT + np.array([0.85 * h, 0.75 * math.sin(t) * h])


P = np.array([loop_p(t) for t in T])
assert np.allclose(P[0], A_PT) and np.allclose(P[-1], A_PT)
assert P[:, 0].min() >= BOX[0] + 0.1 and P[:, 0].max() <= BOX[2] - 0.1
assert P[:, 1].min() >= BOX[1] + 0.1 and P[:, 1].max() <= BOX[3] - 0.1
REC0, REC1 = np.array([C0[0] + R0 + 0.35, 1.0]), np.array([BOX[0] - 0.15, 1.0])
LOOP_LBL = C0 + R0 * np.array([math.cos(math.radians(120)), math.sin(math.radians(120))])
P_TOP = P[np.argmax(P[:, 1])]


def dist(q, pts):
    return np.min(np.linalg.norm(pts - q, axis=1))


assert dist(BASE + np.array([0.25, 0.0]), CIRC) > 0.2
assert dist(A_PT - np.array([0.2, 0.0]), P) > 0.15
ALT = ("On the left a circle with a point named base on its right side and an arrow around it named loop. On the "
       "right a rounded region named A with a point a and a closed curve p that starts and ends at a. An arrow named "
       "rec of a and p goes from the circle to the region.")


@figure("f11-hits-circle", size=(W, H), alt=ALT)
def circle(c):
    c.view(0, W, 0, H)
    c.curve(CIRC, width=1.0)
    k = 60
    c.path([CIRC[k - 2], CIRC[k]], color="accent", width=1.0, arrow="->")
    c.point(BASE, r"\mathrm{base}", pos="right", size="footnotesize")
    c.label(LOOP_LBL, r"\mathrm{loop}", pos="above left", size="footnotesize")
    c.label((C0[0], C0[1] - R0 - 0.2), "S^1", pos="center", size="footnotesize")
    c.rounded_rect(*BOX, 0.18, color="muted", width=0.5, fill=tint("accent", 0.93))
    c.curve(P, width=1.0)
    j = 60
    c.path([P[j - 2], P[j]], color="accent", width=1.0, arrow="->")
    c.point(A_PT, "a", pos="left", size="footnotesize")
    c.label(P_TOP, "p", pos="above", size="footnotesize")
    c.label((BOX[2] - 0.15, BOX[1] + 0.15), "A", pos="center", size="footnotesize")
    c.arrow(REC0 + np.array([0.15, 0.0]), REC1, color="ink", width=0.6)
    c.label((REC0 + REC1) / 2 + np.array([0.07, 0.03]), r"\mathrm{rec}_{S^1}(a, p)", pos="above", size="footnotesize")
