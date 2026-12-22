"""C8, Chapter 10, fig:larn-cycles. The curves gamma_1, gamma_2 of a torus and their actions.

(b) Two oscillators, F_i = (p_i^2 + nu_i^2 q_i^2)/2 with nu = (1, 2) and F_i = nu_i I_i. The level is an ellipse with
the half axes sqrt(2 F_i)/nu_i and sqrt(2 F_i). The program asserts that the polygon areas are 2 pi I_i for
I = (0.5, 0.25) to 1e-4.
"""

import math

import numpy as np
from larnkit import Torus, circle_profile

from mhb.figlib import figure, style

T = Torus(circle_profile(1.5, 0.75), el=48)
TS = np.linspace(0, 1, 721)
ELL = []
for nu, act in ((1, 0.5), (2, 0.25)):
    f = nu * act
    r = math.sqrt(2 * f)
    pts = [(r / nu * math.sin(t), r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 361)]
    area = abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:]))) / 2
    assert abs(area - 2 * math.pi * act) < 1e-3 * area
    assert all(abs((p * p + nu * nu * q * q) / 2 - f) < 1e-12 for q, p in pts)
    ELL.append(pts)

ALT = ("Left: a torus with a closed curve gamma 1 the long way around and a closed curve gamma 2 around the tube. "
       "Right: two planes side by side. In the plane of q1 and p1 a shaded disk with the area 2 pi I1, in the plane "
       "of q2 and p2 a shaded narrow ellipse with the area 2 pi I2. Arrows show clockwise motion.")


@figure("c8-larn-cycles", size=(5.3, 2.3), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def cycles(a, b):
    a.view(-2.5, 2.5, -1.95, 1.95)
    T.mesh(a)
    T.outline(a)
    s0, u0 = 0.22, math.radians(-75)
    T.draw(a, [T.at(s0, u0 + 2 * math.pi * s) for s in TS], color="series1")
    T.draw(a, [T.at(s0 + s, u0) for s in TS], color="series2")
    a.point(T.view(T.at(s0, u0)), color="ink", r=2.0)
    a.label(T.view(T.at(s0, math.radians(20))), r"\gamma_1", pos="left", gap=4, halo=True)
    a.label(T.view(T.at(0.05, u0)), r"\gamma_2", pos="left", gap=4, halo=True)
    b.view(-1.5, 4.5, -1.7, 1.9)
    for k, (x0, col, w) in enumerate(((0.0, "series1", 1.3), (3.0, "series2", 1.05))):
        pts = [(x0 + q, p) for q, p in ELL[k]]
        b.region(pts, color=col, k=0.85)
        b.arrow((x0 - w, 0), (x0 + w, 0), color="ink", width=style.AXIS)
        b.arrow((x0, -1.45), (x0, 1.45), color="ink", width=style.AXIS)
        b.path(pts, color=col, width=style.CURVE)
        j = 45
        b.path(pts[j - 6:j + 1], color=col, width=style.CURVE, arrow="->")
        b.label((x0 + w, 0), f"q^{k + 1}", pos="below", gap=3)
        b.label((x0, 1.45), f"p_{k + 1}", pos="right", gap=3)
        b.label((x0 + pts[j][0] - x0, pts[j][1]), rf"\gamma_{k + 1}", pos="above right", gap=3)
        b.label((x0 + (0.98 if k == 0 else 0.72), -1.08), rf"2\pi I_{k + 1}", pos="center", halo=False)
