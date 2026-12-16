"""G1, Chapter 6, fig:sax-moore-plane. Basic open sets of the Moore plane (def:sax-moore-plane).

The upper half plane y >= 0 is shaded and the axis y = 0 is drawn thick. At the point (A, 0) the program draws the
open discs of radius R and R/2 that touch the axis there, at (B, 0) the disc of radius RB, and about the point P with
y > 0 an open disc of radius RP. Discs are dashed, since they are open, and the point of contact is a solid dot,
since it belongs to the basic set. The program checks that each tangent disc lies in y > 0 (its centre is at height
equal to its radius), that the disc about P lies in y > 0, and that the closed disc of radius R/2 at (A, 0) lies in
the open disc of radius R together with the point (A, 0), on a sample of its boundary (the step of
exr:sax-moore-regular).
"""

import numpy as np

from mhb.figlib import FULL, figure

A, R, B, RB = -1.3, 1.0, 1.4, 0.65
P, RP = (0.35, 1.35), 0.32
assert P[1] - RP > 0
for t in np.linspace(0, 2 * np.pi, 721):
    q = np.array([A + R / 2 * np.cos(t), R / 2 + R / 2 * np.sin(t)])
    d = np.linalg.norm(q - np.array([A, R]))
    assert d < R or np.linalg.norm(q - np.array([A, 0.0])) < 1e-9 or abs(d - R) < 1e-9 and abs(q[1]) < 1e-6

ALT = ("The closed upper half plane, shaded, with the horizontal axis drawn thick. At a point a of the axis two dashed "
       "circles touch the axis from above, a large one of radius r and a small one of radius r/2 inside it; the point "
       "a is a solid dot. At a second point b of the axis one dashed circle touches the axis. Above the axis a point "
       "p has a small dashed circle about it.")


@figure("g1-sax-moore-plane", size=(FULL * 0.9, 2.1), alt=ALT)
def moore(c):
    c.view(-3.0, 3.0, -0.35, 2.25)
    c.region([(-3.0, 0), (3.0, 0), (3.0, 2.25), (-3.0, 2.25)], color="muted", k=0.88)
    c.segment((-3.0, 0), (3.0, 0), color="ink", width=1.2)
    for x, r in ((A, R), (A, R / 2), (B, RB)):
        c.circle((x, r), r, color="accent", width=0.8, dash="dashed")
    c.point((A, 0), "a", pos="below", r=1.6, color="accent")
    c.point((B, 0), "b", pos="below", r=1.6, color="accent")
    c.segment((A, R), (A + R * np.cos(0.6), R + R * np.sin(0.6)), color="muted", width=0.5)
    c.label((A + R / 2 * np.cos(0.6), R + R / 2 * np.sin(0.6)), "r", pos="above", size="scriptsize", gap=1.5)
    c.label((A + R / 2, R / 2), "r/2", pos="right", size="scriptsize", gap=1.5)
    c.circle(P, RP, color="ink", width=0.7, dash="dashed")
    c.point(P, "p", pos="above", r=1.4)
    c.label((2.75, 0), "L", pos="above", size="footnotesize")
