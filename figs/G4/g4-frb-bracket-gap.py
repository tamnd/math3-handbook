"""G4, Chapter 11, fig:frb-bracket-gap.

The gap of four flows. (a) The rotation fields L_z = -y d/dx + x d/dy and L_x = -z d/dy + y d/dz on the unit
sphere. From p the flows of L_z, L_x, -L_z, -L_x for the time t = 0.6 are arcs of circles on the sphere, and the
gap from p to the end is nearly tangent to the sphere. (b) The fields X = d/dx + y d/dz and Y = d/dy from 0 with
t = 0.8: the four flows are straight segments and end at (0, 0, -t^2), below the start.

The program composes the exact flows (rotations in (a), translations in (b)) and checks that every point of (a)
stays on the sphere, that the gap g of (a) has |g . p| below |g|^2 (so it is tangent to first order), that g is
within t^3 of t^2 [L_z, L_x](p), and that the end point of (b) is (0, 0, -t^2).
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere
from mhb.figlib import FULL, figure


def rot_z(s):
    return np.array([[math.cos(s), -math.sin(s), 0], [math.sin(s), math.cos(s), 0], [0, 0, 1]])


def rot_x(s):
    return np.array([[1, 0, 0], [0, math.cos(s), -math.sin(s)], [0, math.sin(s), math.cos(s)]])


TA = 0.6
P0 = np.array([0.55, -0.62, 0.56])
P0 = P0 / np.linalg.norm(P0)
LEGS = [(rot_z, TA), (rot_x, TA), (rot_z, -TA), (rot_x, -TA)]
ARCS = []
q = P0
for rot, s in LEGS:
    arc = [rot(u) @ q for u in np.linspace(0, s, 25)]
    ARCS.append(arc)
    q = arc[-1]
for arc in ARCS:
    for x in arc:
        assert abs(np.linalg.norm(x) - 1) < 1e-12
GAP = q - P0
assert abs(GAP @ P0) <= GAP @ GAP + 1e-15


def lz(x):
    return np.array([-x[1], x[0], 0.0])


def lx(x):
    return np.array([0.0, -x[2], x[1]])


# [L_z, L_x] = D(L_x) L_z - D(L_z) L_x, with the constant matrices D(L_x) and D(L_z).
DLZ = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)
DLX = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)
BR = DLX @ lz(P0) - DLZ @ lx(P0)
assert np.linalg.norm(GAP - TA**2 * BR) < TA**3

TB = 0.8
B_PTS = [np.zeros(3), np.array([TB, 0, 0]), np.array([TB, TB, 0]), np.array([0, TB, -TB**2]),
         np.array([0, 0, -TB**2])]
# The flow of -X from (t, t, 0): x decreases by t and z by y t = t^2.
assert np.allclose(B_PTS[2] + np.array([-TB, 0, -TB * B_PTS[2][1]]), B_PTS[3])
assert np.allclose(B_PTS[-1], (0, 0, -TB**2))
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere with four short arcs on its surface that start at a point and almost "
       "close up; a small arrow joins the start to the end along the surface. On the right, four straight "
       "segments in space start at the origin, go forward, sideways, back and sideways again, and end straight "
       "below the start; a dashed arrow marks the drop.")


@figure("g4-frb-bracket-gap", size=(FULL, 2.5), panels=2, view=(-28, 20), share=False, alt=ALT)
def bracket_gap(a, b):
    s = Scene(a)
    s.surface(SPH, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    s.draw()
    cols = ("series1", "series2", "series1", "series2")
    for arc, col in zip(ARCS, cols):
        pts = [1.003 * x for x in arc]
        a.path(pts[:-1], color=col, width=1.0)
        a.arrow(pts[-3], pts[-1], color=col, width=1.0)
    a.arrow(P0 * 1.003, q * 1.003, color="series3", width=1.0)
    a.point(P0 * 1.003, r=1.3)
    a.label(P0, "p", pos="below left", size="footnotesize")
    a.label(ARCS[0][12], "L_z", pos="above", color="series1", size="footnotesize", gap=4.0)
    a.label(ARCS[1][12], "L_x", pos="right", color="series2", size="footnotesize", gap=4.0)
    s = Scene(b)
    s.surface(patch((0.3, 0.3, 0), (1, 0, 0), (0, 1, 0), 0.75, n=2), color="muted", edge="light", width=0.2,
              k=(0.85, 0.92), opacity=0.6)
    s.draw()
    names = ("X", "Y", "-X", "-Y")
    pos = ("below left", "above", "right", "below")
    for i in range(4):
        col = cols[i]
        b.arrow(B_PTS[i], B_PTS[i + 1], color=col, width=1.0)
        b.label((B_PTS[i] + B_PTS[i + 1]) / 2, names[i], pos=pos[i], color=col, size="footnotesize")
    b.arrow(B_PTS[0], B_PTS[-1], color="series3", width=0.9, dash="dashed")
    b.point(B_PTS[0], r=1.3)
    b.label(B_PTS[0], "0", pos="above left", size="footnotesize")
    b.label(B_PTS[-1], r"(0, 0, -t^2)", pos="left", color="series3", size="footnotesize")
