"""C24, Chapter 3, fig:obsv-satellite. The orbit, the planned position and the satellite with its two errors.

The planned position P moves on the circle of radius 1. The satellite Q has the radius 1 + r and the angle of P plus s.
The errors are drawn large, r = 0.25 and s = 0.35, so that they can be seen. The program checks the distance of Q from
the centre and the angle between the rays to P and to Q.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

PHI, R_ERR, S_ERR = math.radians(35.0), 0.25, 0.35
P = np.array([math.cos(PHI), math.sin(PHI)])
Q = (1 + R_ERR) * np.array([math.cos(PHI + S_ERR), math.sin(PHI + S_ERR)])
FOOT = Q / np.linalg.norm(Q)
assert abs(np.linalg.norm(Q) - (1 + R_ERR)) < 1e-12 and abs(np.linalg.norm(FOOT) - 1) < 1e-12
cosang = P @ Q / (np.linalg.norm(P) * np.linalg.norm(Q))
assert abs(math.acos(cosang) - S_ERR) < 1e-12
TURN0, TURN1 = 120.0, 150.0

ALT = ("A circle of radius 1 about a small disc, the Earth, at the centre. A point P on the circle marks the planned "
       "position. A second point Q lies a little outside the circle and a little further counterclockwise. A thin "
       "line goes from the Earth to P and a line goes from the Earth to Q, and the angle between them is marked s. "
       "The short piece of the line to Q between the circle and Q is marked r. An arrow on the circle, marked omega, "
       "shows the direction of the motion.")


@figure("c24-obsv-satellite", size=(2.8, 2.6), aspect="equal", alt=ALT)
def satellite(a):
    a.view(-1.45, 1.45, -1.35, 1.45)
    a.circle((0.0, 0.0), 1.0, color="ink", width=0.8)
    a.circle((0.0, 0.0), 0.16, color="muted", width=0.5, fill=tint("muted", 0.25))
    a.segment(0.16 * P, P, color="muted", width=0.5)
    a.segment(0.16 * FOOT, FOOT, color="ink", width=0.5)
    a.segment(FOOT, Q, color="accent", width=1.2)
    a.angle((0.0, 0.0), P, Q, label="s", r=20.0)
    a.point(P, label="P", pos="right", gap=4)
    a.point(Q, label="Q", pos="above right", color="accent")
    mid = (FOOT + Q) / 2
    a.label(mid, "r", pos="left", gap=3, color="accent")
    arc = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in np.linspace(TURN0, TURN1, 20)]
    a.path(arc, color="ink", width=0.8, arrow="->")
    a.label((1.12 * math.cos(math.radians(135)), 1.12 * math.sin(math.radians(135))), r"\omega", pos="above left",
            gap=1)
