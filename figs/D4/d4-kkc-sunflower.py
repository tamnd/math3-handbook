"""D4, Chapter 12, fig:kkc-sunflower. A sunflower with 3 petals: three sets of size 4 that pairwise meet in the same
kernel of 2 points.

The method: the sets are S_i = K together with the petal P_i, for a kernel K of 2 points and 3 disjoint petals of 2
points. The program checks that the three sets are distinct, that each pairwise intersection is K, and that the
petals are disjoint. Each set is drawn as an ellipse from the center outward, at the angles 90, 210 and 330 degrees.
"""

import itertools
import math

from mhb.figlib import HALF, figure

K = {"k1", "k2"}
PETALS = [{"a1", "a2"}, {"b1", "b2"}, {"c1", "c2"}]
SETS = [K | p for p in PETALS]
assert len({frozenset(s) for s in SETS}) == 3
assert all(a & b == K for a, b in itertools.combinations(SETS, 2))
assert all(not (p & q) for p, q in itertools.combinations(PETALS, 2))
assert all(len(s) == 4 for s in SETS)

ANGLES = [90, 210, 330]
ALT = ("Three long ellipses that meet in the center, at the angles of a three-pointed star. Two larger dots at the "
       "center form the kernel, inside all three ellipses. Each ellipse holds two more dots, its petal, away from "
       "the center.")


def ellipse(a_deg, a=1.25, b=0.42, shift=0.75, n=72):
    t = math.radians(a_deg)
    ux, uy = math.cos(t), math.sin(t)
    pts = []
    for k in range(n):
        s = 2 * math.pi * k / n
        x, y = shift + a * math.cos(s), b * math.sin(s)
        pts.append((x * ux - y * uy, x * uy + y * ux))
    return pts


def along(a_deg, d, side=0.0):
    t = math.radians(a_deg)
    return (d * math.cos(t) - side * math.sin(t), d * math.sin(t) + side * math.cos(t))


@figure("d4-kkc-sunflower", size=(HALF, 2.4), alt=ALT)
def sunflower(c):
    for i, a in enumerate(ANGLES):
        c.polygon(ellipse(a), color="muted", width=0.8)
        c.point(along(a, 1.15, 0.15), r=1.8, color="ink")
        c.point(along(a, 1.6, -0.12), r=1.8, color="ink")
        c.label(along(a, 2.15), f"S_{i + 1}", pos="center", size="footnotesize")
    c.point((-0.12, -0.05), r=2.4, color="accent")
    c.point((0.14, 0.06), r=2.4, color="accent")
    c.label((0.0, -0.85), "K", pos="center", size="footnotesize", color="accent")
