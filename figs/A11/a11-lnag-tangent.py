"""A11, Chapter 2, fig:lnag-tangent. A slice of SL_2 through 1 and its tangent plane at 1.

SL_2 has dimension 3 and lies in a space of dimension 4, so the figure shows the slice S of the symmetric matrices
(a, b; b, d) in SL_2. With a = w + z and d = w - z the equation ad - b^2 = 1 reads w^2 = 1 + z^2 + b^2, and the sheet
through 1 is w = sqrt(1 + z^2 + b^2). The gradient of ad - b^2 at 1 is (d, -2b, a) = (1, 0, 1) in the coordinates
(a, b, d), so the tangent plane at 1 is a + d = 0 inside the slice: the matrices (z, b; b, -z) of trace 0, drawn at
the height w = 1. The program checks these facts.
"""

import math

from mhb.figlib import FULL, figure


def det_slice(z, b, w):
    a, d = w + z, w - z
    return a * d - b * b


for z in (-1.0, 0.0, 0.4, 1.2):
    for b in (-0.8, 0.0, 0.6):
        assert math.isclose(det_slice(z, b, math.sqrt(1 + z * z + b * b)), 1.0)
a, b, d = 1.0, 0.0, 1.0
grad = (d, -2 * b, a)
assert grad == (1.0, 0.0, 1.0)
for z in (-1.0, 0.5):
    for bb in (-0.7, 0.3):
        tangent = (z, bb, -z)                 # the entries a, b, d of (z, b; b, -z)
        assert math.isclose(sum(g * t for g, t in zip(grad, tangent)), 0.0)

ALT = ("A bowl-shaped surface, one sheet of a hyperboloid, drawn in space with coloured rings and meridians: a slice "
       "of SL_2. At its lowest point, the black dot labelled 1, it touches a flat shaded square, the tangent plane, "
       "labelled T_1 of the group, the matrices of trace 0.")

VIEW = (-50, 16)
RS = [0.5, 1.0, 1.4]
SIDE = 1.2


def lift(z, b):
    return (z, b, math.sqrt(1 + z * z + b * b))


@figure("a11-lnag-tangent", size=(FULL * 0.6, 2.3), alt=ALT, view=VIEW)
def tangent(c):
    sq = [(-SIDE, -SIDE, 1.0), (SIDE, -SIDE, 1.0), (SIDE, SIDE, 1.0), (-SIDE, SIDE, 1.0)]
    c.polygon3(sq, fill="muted", k=0.85, opacity=0.6, edge="muted")
    for k in range(12):
        s = 2 * math.pi * k / 12
        c.curve([lift(r * math.cos(s), r * math.sin(s)) for r in [0.05 * i for i in range(29)]], width=0.6)
    for r in RS:
        c.curve([lift(r * math.cos(s), r * math.sin(s)) for s in [2 * math.pi * k / 96 for k in range(97)]],
                width=0.9)
    c.point((0.0, 0.0, 1.0), r=2.2)
    c.label((0.0, 0.0, 1.0), "1", pos="below", gap=5, halo=True)
    c.label((SIDE, -SIDE, 1.0), r"T_1 G:\ \operatorname{tr} X = 0", pos="below right", size="footnotesize", gap=3)
    c.label(lift(-1.4, 0.0), r"S \subset \mathrm{SL}_2", pos="above left", color="accent", gap=7)
