"""N11, Chapter 5, fig:emx-moving-plane. A cap of the unit disc and its mirror image, and w_lambda for u = 1 - |x|^2.

The program checks that the mirror image of the cap lies in the disc, and that w_lambda = 4 lambda (x_1 - lambda) on
the axis.
"""

import math

from mhb.figlib import FULL, figure

LAM = 0.4
T = math.acos(LAM)
ARC = [(math.cos(T * (i / 40 - 1)), math.sin(T * (i / 40 - 1))) for i in range(81)]
IMAGE = [(2 * LAM - x, y) for x, y in ARC]
assert all(math.hypot(x, y) < 1 + 1e-12 for x, y in IMAGE)
assert abs(IMAGE[40][0] - (2 * LAM - 1)) < 1e-12
for lam in (0.2, 0.4, 0.6):
    for i in range(11):
        x = lam + (1 - lam) * i / 10
        assert abs((1 - (2 * lam - x) ** 2) - (1 - x * x) - 4 * lam * (x - lam)) < 1e-12

P = (0.72, 0.42)
Q = (2 * LAM - P[0], P[1])
assert math.hypot(*P) < 1

ALT = ("(a) A unit circle with a vertical line at x_1 = 0.4. The cap to the right of the line is shaded dark, and its "
       "mirror image to the left of the line is shaded light and lies inside the circle. A point x in the cap and its "
       "image are joined by a horizontal dashed segment. (b) Three rising straight segments over the axis x_1. They "
       "start at 0 for x_1 = 0.2, 0.4 and 0.6 and end at x_1 = 1 with the heights 0.64, 0.96 and 0.96.")


@figure("n11-emx-moving-plane", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-1.15, 1.25, -1.2, 1.3)
    one.polygon(IMAGE, fill="light!35", color="light!35", width=0.2, layer=0)
    one.polygon(ARC, fill="accent!30", color="accent!30", width=0.2, layer=0)
    one.path([(math.cos(math.pi * i / 60), math.sin(math.pi * i / 60)) for i in range(121)], color="ink", width=1.1)
    one.path(IMAGE, color="muted", width=0.9, dash="dashed")
    one.segment((LAM, -1.15), (LAM, 1.15), color="accent", width=1.3)
    one.segment(P, Q, color="muted", width=0.7, dash="dashed")
    one.point(P, color="ink", r=1.8)
    one.point(Q, color="ink", r=1.8)
    one.point((0, 0), color="ink", r=1.2)
    one.label(P, "x", pos="below", size="footnotesize", gap=3)
    one.label(Q, r"x^\lambda", pos="below", size="footnotesize", gap=3)
    one.label((0.72, -0.1), r"\Sigma_\lambda", pos="center", size="footnotesize")
    one.label((LAM, 1.15), r"x_1 = \lambda", pos="right", size="footnotesize", gap=3)
    one.label((-0.62, 0), "B", pos="center", size="footnotesize")
    one.label((0, 0), "0", pos="below left", size="footnotesize", gap=2)
    two.axes(0, 1.05, 0, 1.1, xlabel="x_1", ylabel=r"w_\lambda", xticks=[0.2, 0.4, 0.6, 1], yticks=[0.5, 1], over=0.06)
    for lam, color, width in ((0.2, "muted", 1.2), (0.4, "accent", 1.6), (0.6, "ink", 1.2)):
        two.segment((lam, 0), (1, 4 * lam * (1 - lam)), color=color, width=width)
        two.point((lam, 0), color=color, r=1.6)
    two.label((0.5, 0.24), r"\lambda = 0.2", pos="above left", size="footnotesize", gap=2)
    two.label((0.7, 0.48), r"0.4", pos="above left", size="footnotesize", gap=2)
    two.label((0.71, 0.264), r"0.6", pos="below right", size="footnotesize", gap=2)
