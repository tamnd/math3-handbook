"""N13, Chapter 12, fig:hkk-meyer. Discs that touch the origin and grow to a half-plane, and five discs of one radius.

The program checks that a point with x.v > 0 is in the disc with the center r v for large r, and a point with x.v <= 0 in none.
"""

import math

from mhb.figlib import FULL, figure

A = math.radians(30)
V = (math.cos(A), math.sin(A))


def inside(x, r):
    return math.hypot(x[0] - r * V[0], x[1] - r * V[1]) < r


for x in ((0.1, 1.0), (2.0, -3.0), (-0.5, 1.0)):
    assert (x[0] * V[0] + x[1] * V[1] > 0) == inside(x, 1000)
assert not any(inside((-0.6, 1.0), r) for r in (1, 2, 4, 1000))
ANGLES = [90 + 72 * j for j in range(5)]

ALT = ("Left: three circles of growing size that all touch a slanted line at 0. The side of the line that contains them is shaded, "
       "and an arrow v points into it. Right: five circles of one size through 0 with the centers around 0, and a dashed circle "
       "of the same size with the center 0.")


@figure("n13-hkk-meyer", size=(FULL * 0.85, 2.3), panels=2, share=False, alt=ALT)
def meyer(left, right):
    w = (-V[1], V[0])
    L = 3.4
    p, q = (L * w[0], L * w[1]), (-L * w[0], -L * w[1])
    far = 4.6
    left.view(-2.0, 4.4, -2.6, 3.4)
    box = [(-2.0, -2.6), (4.4, -2.6), (4.4, 3.4), (-2.0, 3.4)]
    half = []                       # the window cut to x.v > 0
    for a, b in zip(box, box[1:] + box[:1]):
        da, db = a[0] * V[0] + a[1] * V[1], b[0] * V[0] + b[1] * V[1]
        if da > 0:
            half.append(a)
        if da * db < 0:
            t = da / (da - db)
            half.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    left.region(half, color="accent", k=0.88)
    left.line(p, q, color="ink", width=0.8)
    for r in (1, 2, 4):
        left.circle((r * V[0], r * V[1]), r, color="accent", width=1.0)
    left.arrow((0, 0), V, color="ink", width=1.0)
    left.label((V[0] * 0.6, V[1] * 0.6), "v", pos="below right", size="small", gap=1.5)
    left.point((0, 0), "0", pos="left", size="small")
    left.caption = "$r = 1$, $2$ and $4$"
    right.circle((0, 0), 1, color="ink", width=1.0, dash="dashed")
    for a in ANGLES:
        c = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        right.circle(c, 1, color="accent", width=0.9)
        right.arrow((0, 0), c, color="ink", width=0.7)
    right.caption = "five discs of one radius"
