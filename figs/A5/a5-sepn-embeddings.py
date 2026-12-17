"""A5, Chapter 4, fig:sepn-embeddings. The three embeddings of Q(cbrt 2) into C.

An embedding of Q(theta), theta = 2^(1/3), into C over Q is fixed by the image of theta, which must be a root of
x^3 - 2: theta, omega theta or omega^2 theta. So there are three, and only sigma_1 has its image in R. The program
checks the roots and that only the first is real.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
ROOTS = [T, W * T, W * W * T]
assert all(abs(z ** 3 - 2) < 1e-12 for z in ROOTS)
assert [abs(z.imag) < 1e-12 for z in ROOTS] == [True, False, False]

ALT = ("Left: a box marked Q of the cube root of 2 with the dot theta inside. Right: the complex plane with the "
       "three cube roots of 2 on a dashed circle: theta on the positive real axis, omega theta up and to the left, "
       "omega squared theta down and to the left. Three curved arrows marked sigma 1, sigma 2 and sigma 3 run from "
       "the dot in the box to theta, omega theta and omega squared theta.")

SRC = (-3.2, 0.0)


@figure("a5-sepn-embeddings", size=(5.0, 2.4), alt=ALT)
def embeddings(c):
    c.rounded_rect(SRC[0] - 0.55, -0.45, SRC[0] + 0.55, 0.45, 0.12, color="ink", width=0.6, fill="white")
    c.label((SRC[0], 0.45), r"\mathbb{Q}(\sqrt[3]{2})", pos="above")
    c.point(SRC, r"\theta", pos="below", r=2.4)

    c.axes(-1.5, 1.7, -1.4, 1.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="", over=0.25)
    c.circle((0, 0), T, color="light", width=0.5, dash="dashed")
    pts = [(z.real, z.imag) for z in ROOTS]
    for p, nm, pos in zip(pts, (r"\theta", r"\omega\theta", r"\omega^2\theta"),
                          ("below right", "above right", "below right")):
        c.point(p, nm, pos=pos, color="accent", r=2.6, lcolor="ink")

    s = (SRC[0] + 0.12, SRC[1])
    c.path([(SRC[0] + 0.1, 0.12), (-1.8, 1.05), (pts[1][0] - 0.12, pts[1][1] + 0.02)], smooth=True, arrow="->",
           width=0.6)
    c.label((-1.95, 1.0), r"\sigma_2", pos="above", size="footnotesize")
    c.path([(SRC[0] + 0.1, -0.12), (-1.8, -1.05), (pts[2][0] - 0.12, pts[2][1] - 0.02)], smooth=True, arrow="->",
           width=0.6)
    c.label((-1.95, -1.0), r"\sigma_3", pos="below", size="footnotesize")
    c.path([s, (-1.4, 0.32), (0.3, 0.32), (pts[0][0] - 0.1, 0.06)], smooth=True, arrow="->", width=0.6)
    c.label((-1.2, 0.3), r"\sigma_1", pos="above", size="footnotesize")
