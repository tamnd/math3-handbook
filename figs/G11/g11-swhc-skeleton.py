"""G11, Chapter 2, fig:swhc-skeleton. A 2-cell, its frame u_alpha, and the frame s of the 1-skeleton on its boundary.

The picture is schematic and in the plane, so a frame is drawn as two vectors. Over the disc the frame u_alpha is constant:
(e1, e2) at each drawn point. At the boundary point z = exp(i t) the frame s(phi_alpha(z)) = u_alpha(z) g_alpha(z) is drawn as the
rotation R(t) of (e1, e2), so g_alpha is the loop t -> R(t) of rotations. The program checks that R(t) is a rotation and that
R(2 pi) = R(0), so the loop closes. To the right, the 1-skeleton X^1 is a wedge of two circles with the frame s along it. In the
trivialization by s this frame is constant, so it is drawn as (e1, e2) everywhere.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
H = 0.24                      # the length of a drawn frame vector
E1, E2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
NB = 12                       # the frames on the boundary circle
CW = (np.array([3.15, 0.0]), np.array([4.15, 0.0]))   # the centres of the two circles of X^1
RW = 0.5


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


for t in np.linspace(0, TAU, 25):
    M = rot(t)
    assert np.allclose(M.T @ M, np.eye(2)) and abs(np.linalg.det(M) - 1) < 1e-12
assert np.allclose(rot(TAU), rot(0))
assert abs(np.linalg.norm(CW[1] - CW[0]) - 2 * RW) < 1e-12          # the two circles touch in one point
INNER = [(0.0, 0.0), (-0.45, 0.42), (0.45, 0.42), (-0.45, -0.42), (0.45, -0.42)]
for p in INNER:
    assert np.linalg.norm(p) + H * math.sqrt(2) < 1

ALT = ("On the left, a disc with five small frames inside it, each a pair of arrows pointing right and up, all the same: the frame "
       "u_alpha. The disc has the label D^2. Round the rim, twelve frames of a second colour turn once as they go round: the frame s, which differs from "
       "u_alpha by the loop g_alpha; this label stands at the rim. An arrow phi_alpha leads to the right, to a figure eight labelled X^1, with small frames s "
       "along it that all point the same way.")


def frame(ax, p, M, color):
    p = np.asarray(p, dtype=float)
    ax.arrow(p, p + H * (M @ E1), color=color, width=0.9)
    ax.arrow(p, p + H * (M @ E2), color=color, width=0.9)


@figure("g11-swhc-skeleton", size=(FULL, 2.1), alt=ALT)
def skeleton(a):
    a.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, TAU, 145)], color="series3")
    a.circle((0, 0), 1.0, color="ink", width=1.1)
    for p in INNER:
        frame(a, p, np.eye(2), "series2")
    for k in range(NB):
        t = TAU * k / NB
        frame(a, (math.cos(t), math.sin(t)), rot(t), "series1")
    a.label((0.45, -0.42), r"u_\alpha", pos="below", color="series2", gap=3)
    a.label((math.cos(0.3 * math.pi), math.sin(0.3 * math.pi)), r"g_\alpha", pos=40, color="series1", gap=16)
    a.label((0, -0.74), "D^2", pos="center")
    a.arrow((1.5, 0), (2.35, 0), color="ink", width=0.9, label=r"\phi_\alpha", pos="above", at=0.5)
    for c in CW:
        a.circle(c, RW, color="ink", width=1.1)
        for k in range(4):
            t = TAU * k / 4 + TAU / 8
            frame(a, c + RW * np.array([math.cos(t), math.sin(t)]), np.eye(2), "series1")
    a.point((CW[0] + CW[1]) / 2, color="ink")
    a.label(CW[1] + np.array([RW, 0]), "s", pos="right", color="series1", gap=4)
    a.label((CW[0] + CW[1]) / 2 + np.array([0, -RW]), "X^1", pos="below", gap=8)
