"""D7, Chapter 7, fig:sunf-kernel. The two kinds of base for k = 3 and t = 1. Checked for n = 7: the family over the
base {1} has C(6, 2) members, the family over 12, 13, 23 has 3(n - 3) + 1 <= 3(n - 2) members, and both families
are intersecting."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

n = 7
TRI = [frozenset(t) for t in combinations(range(1, n + 1), 3)]
STAR = [t for t in TRI if 1 in t]
MAJ = [t for t in TRI if len(t & {1, 2, 3}) >= 2]
assert len(STAR) == math.comb(n - 1, 2) and len(MAJ) == 3 * (n - 3) + 1 <= 3 * (n - 2)
for fam in (STAR, MAJ):
    assert all(x & y for x, y in combinations(fam, 2))

ALT = ("Two panels. On the left a marked point 1 and four triples drawn as shaded triangles with the corner 1. On the "
       "right a marked triangle with the corners 1, 2, 3. On each of its sides stand two thin triangles, whose third "
       "corners are further points.")


@figure("d7-sunf-kernel", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def draw(a, b):
    for i in range(4):
        t = math.radians(45 + 90 * i)
        p = [(1.5 * math.cos(t + s), 1.2 * math.sin(t + s)) for s in (-0.38, 0.38)]
        a.region([(0, 0), *p], color="accent", k=style.REGION)
        a.polygon([(0, 0), *p], width=style.VECTOR)
        for z in p:
            a.point(z)
    a.point((0, 0), "1", pos="above", color="accent", r=3)
    v = [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in (90, 210, 330)]
    for i, j in ((0, 1), (1, 2), (2, 0)):
        (x0, y0), (x1, y1) = v[i], v[j]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        for s in (-0.42, 0.42):
            z = (2.3 * mx + s * (x1 - x0) / 1.7, 2.3 * my + s * (y1 - y0) / 1.7)
            b.polygon([v[i], v[j], z], width=style.CTRL, color="muted")
            b.point(z)
    b.polygon(v, color="accent", width=style.CURVE)
    for i, (d, z) in enumerate(zip((90, 210, 330), v)):
        b.point(z, str(i + 1), pos=d, color="accent", r=3)
