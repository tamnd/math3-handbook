"""D7, Chapter 7, fig:sunf-opening. (a) Two disjoint triangles; (b) three sets with four points each and one common
point. Checked: among the six edges no three share a point and no three are pairwise disjoint, no further edge on six
points can be added, and every two of the three sets meet in the marked point only."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

EDGES = [frozenset(e) for e in [(1, 2), (2, 3), (1, 3), (4, 5), (5, 6), (4, 6)]]


def sunflower(*sets):
    core = frozenset.intersection(*sets)
    return all(a & b == core for a, b in combinations(sets, 2))


assert not any(sunflower(*t) for t in combinations(EDGES, 3))
for e in combinations(range(1, 7), 2):
    if frozenset(e) not in EDGES:
        assert any(sunflower(frozenset(e), *t) for t in combinations(EDGES, 2))

O = (0.0, 0.0)
RADII = (0.62, 1.0, 1.38)
PETALS = []
for i in range(3):
    t = math.radians(90 + 120 * i)
    PETALS.append([(r * math.cos(t), r * math.sin(t)) for r in RADII])
assert all(len(set(p) | {O}) == 4 for p in PETALS)
assert all(set(p) & set(q) == set() for p, q in combinations(PETALS, 2))

ALT = ("Two panels. On the left two separate triangles with corners 1, 2, 3 and 4, 5, 6. On the right three long loops "
       "around a common marked point. Each loop holds the marked point and three points of its own.")


def loop(c, t, a, b, w):
    """The boundary of a capsule in the direction t, from -a to b, with half width w."""
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    pts = []
    for k in range(25):
        s = -math.pi / 2 + math.pi * k / 24
        x, y = b + w * math.cos(s), w * math.sin(s)
        pts.append((x * u[0] + y * v[0], x * u[1] + y * v[1]))
    for k in range(25):
        s = math.pi / 2 + math.pi * k / 24
        x, y = -a + w * math.cos(s), w * math.sin(s)
        pts.append((x * u[0] + y * v[0], x * u[1] + y * v[1]))
    c.region(pts, color="accent", k=style.REGION)
    c.polygon(pts, color="ink", width=style.VECTOR)


@figure("d7-sunf-opening", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def draw(a, b):
    q = {1: (0, 0), 2: (1.5, 0), 3: (0.75, 1.3), 4: (2.6, 0), 5: (4.1, 0), 6: (3.35, 1.3)}
    pos = {1: "below", 2: "below", 3: "above", 4: "below", 5: "below", 6: "above"}
    for e in EDGES:
        i, j = sorted(e)
        a.segment(q[i], q[j], color="ink", width=style.VECTOR)
    for i, p in q.items():
        a.point(p, str(i), pos=pos[i])
    for i in range(3):
        loop(b, math.radians(90 + 120 * i), 0.0, 1.4, 0.24)
    for p in PETALS:
        for z in p:
            b.point(z)
    b.point(O, color="accent", r=3)
