"""F8 Chapter 6, fig:rcfm-shadow. The ball x^2 + y^2 + z^2 <= 1 without the point (1, 0, 0), and its shadow on z = 0.

The program checks at sample points that the shadow is the closed disc without (1, 0): a point inside the disc has
the two points (x, y, +-h) above it, a point of the circle other than (1, 0) has (x, y, 0), and (1, 0) has only the
removed point.
"""

import math

from mhb.figlib import FULL, Camera, figure

CAM = Camera(-55, 22)


def in_set(p):
    x, y, z = p
    return x * x + y * y + z * z <= 1 + 1e-12 and (x, y, z) != (1, 0, 0)


def above(x, y):
    """A point of the set over (x, y), or None."""
    d = 1 - x * x - y * y
    if d < -1e-12:
        return None
    h = math.sqrt(max(d, 0)) / 2
    for z in (h, -h, 0.0):
        if in_set((x, y, z)):
            return (x, y, z)
    return None


assert above(1, 0) is None and above(0.3, -0.4) and above(0, 1) and above(-1, 0) and above(1.01, 0) is None
for k in range(1, 72):
    a = 2 * math.pi * k / 72
    assert above(math.cos(a), math.sin(a)) is not None

ALT = ("A ball drawn by its outline circle, with three axes x, y, z from its centre. The disc in which the ball "
       "meets the plane z = 0 is shaded: this is the shadow. On the edge of the disc, where the positive x axis "
       "leaves the ball, an empty circle marks the missing point (1, 0, 0). A vertical dashed line drops "
       "from a point of the ball to its shadow. A dot on the z axis marks the point (0, 0, 1), and a dot at the "
       "centre marks its shadow.")


@figure("f8-rcfm-shadow", size=(FULL * 0.72, 2.6), view=(-55, 22), alt=ALT)
def shadow(c):
    n = 144
    ring = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n), 0.0) for k in range(n)]
    c.path(ring, color=None, closed=True, fill="accent!25", layer=1)
    front = [p for p in ring if CAM.depth(p) >= 0]
    back = [p for p in ring if CAM.depth(p) < 0]
    for part, dash in ((back, "dashed"), (front, "solid")):
        part = sorted(part, key=lambda p: math.atan2(p[1], p[0]) % (2 * math.pi))
        pieces, cur = [], [part[0]]
        for p, q in zip(part, part[1:]):
            if math.dist(p, q) > 0.1:
                pieces.append(cur)
                cur = []
            cur.append(q)
        pieces.append(cur)
        if len(pieces) > 1 and math.dist(pieces[-1][-1], pieces[0][0]) < 0.1:
            pieces = [pieces[-1] + pieces[0]] + pieces[1:-1]
        for pc in pieces:
            c.path(pc, color="accent", width=0.9, dash=dash)
    sil = [tuple(math.cos(t) * CAM.right + math.sin(t) * CAM.up)
           for t in (2 * math.pi * k / n for k in range(n))]
    c.path(sil, color="ink", width=1.0, closed=True)
    for e, name in (((1.6, 0, 0), "x"), ((0, 1.6, 0), "y"), ((0, 0, 1.5), "z")):
        c.arrow((0, 0, 0), e, color="muted", width=0.5, label=name)
    for p in ((0.0, 0.0, 1.0), (-0.35, 0.45, 0.65)):
        c.helper(p, (p[0], p[1], 0.0))
        c.point(p, r=1.5)
        c.point((p[0], p[1], 0.0), r=1.5, color="accent")
    c.point((1, 0, 0), r=2.4, hollow=True, color="accent", label="(1, 0, 0)", pos="below left", halo=True)
