"""G7, Chapter 7, fig:bzt-pascal. A hexagon q_1 ... q_6 in an ellipse that crosses itself, and the Pascal line."""

import numpy as np

from mhb.figlib import FULL, figure, style

A, B = 2.0, 1.25
ANGLE = [152, 262, 38, 215, 82, 318]        # of q_1, ..., q_6 in degrees
Q = [np.array([A * np.cos(np.radians(t)), B * np.sin(np.radians(t))]) for t in ANGLE]
hom = lambda p: np.array([p[0], p[1], 1.0])
L = [np.cross(hom(Q[i]), hom(Q[(i + 1) % 6])) for i in range(6)]
R = []
for i in range(3):
    p = np.cross(L[i], L[i + 3])
    R.append(p[:2] / p[2])
assert abs(np.linalg.det([hom(p) for p in R])) < 1e-12
assert all((p[0] / A)**2 + (p[1] / B)**2 < 0.95 for p in R)
assert min(np.hypot(*(R[i] - R[j])) for i in range(3) for j in range(i)) > 0.4

ALT = ("An ellipse with six points q_1 to q_6 that are joined in this order by a closed path of six segments. The "
       "path crosses itself. The three points r_1, r_2, r_3 where opposite sides cross lie inside the ellipse, on a "
       "dashed line that goes on beyond it.")


@figure("g7-bzt-pascal", size=(FULL * 0.68, 2.35), alt=ALT)
def pascal(c):
    c.view(-2.55, 2.55, -1.75, 1.75)
    a = np.linspace(0, 2 * np.pi, 145)
    c.path(np.column_stack([A * np.cos(a), B * np.sin(a)]), color="accent", width=style.CURVE, closed=True)
    c.line(R[0], R[2], color="ink", width=0.9, dash="dashed")
    for i in range(6):
        c.segment(Q[i], Q[(i + 1) % 6], color="ink", width=0.7)
    for i, (p, t) in enumerate(zip(Q, ANGLE), 1):
        n = (np.cos(np.radians(t)) / A, np.sin(np.radians(t)) / B)
        c.point(p, color="ink")
        c.label(p, f"q_{i}", pos=float(np.degrees(np.arctan2(n[1], n[0]))), gap=4)
    for i, p in enumerate(R, 1):
        c.point(p, color="accent", r=2.0)
        c.label(p, f"r_{i}", pos="above", gap=6, size="footnotesize")
