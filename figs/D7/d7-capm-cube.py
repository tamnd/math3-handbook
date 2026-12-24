"""D7, Chapter 9, fig:capm-cube. Two ways to cover seven vertices of the cube with three planes: x_i = 1 for i = 1, 2, 3, and
x_1 + x_2 + x_3 = k for k = 1, 2, 3. Checked: each family covers all vertices but the origin, and no two planes of the form
a x = 1 with coefficients that are multiples of 1/6 between -2 and 2 cover the seven vertices."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import product  # noqa: E402

V = list(product((0, 1), repeat=3))
FACES = [((1, 0, 0), 1), ((0, 1, 0), 1), ((0, 0, 1), 1)]
SUMS = [((1, 1, 1), k) for k in (1, 2, 3)]


def on(v, plane):
    a, b = plane
    return sum(p * q for p, q in zip(a, v)) == b


for fam in (FACES, SUMS):
    assert [v for v in V if not any(on(v, h) for h in fam)] == [(0, 0, 0)]
SIDES = set()
for a in product(range(-12, 13), repeat=3):
    SIDES.add(frozenset(v for v in V if on(v, (a, 6))))
assert not any(len(s | t) == 7 for s in SIDES for t in SIDES)

ALT = ("Two drawings of a cube. In the left one the three faces that do not contain the origin are shaded. In the "
       "right one a triangle through three corners, a second triangle through three other corners and a small "
       "triangle at the last corner are shaded. In both the corner at the origin is hollow and lies on no shaded "
       "piece.")


def at(p):
    x, y, z = p
    return (1.55 * y - 0.75 * x, 1.45 * z - 0.5 * x)


EDGES = [(u, v) for u in V for v in V if u < v and sum(p != q for p, q in zip(u, v)) == 1]


@figure("d7-capm-cube", size=(FULL, 2.4), panels=2, aspect="equal", alt=ALT)
def draw(p, q):
    faces = [[(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
             [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]]
    for k, f in zip((0.85, 0.7, 0.92), faces):
        p.region([at(v) for v in f], color="accent", k=k)
    e = 0.42
    tri = [[(1, 0, 0), (0, 1, 0), (0, 0, 1)], [(1, 1, 0), (0, 1, 1), (1, 0, 1)],
           [(1 + e, 1 - e / 2, 1 - e / 2), (1 - e / 2, 1 + e, 1 - e / 2), (1 - e / 2, 1 - e / 2, 1 + e)]]
    for k, f in zip((0.85, 0.7, 0.55), tri):
        assert len({round(sum(v), 9) for v in f}) == 1
        q.region([at(v) for v in f], color="accent", k=k)
        q.polygon([at(v) for v in f], color="accent", width=style.VECTOR)
    for c in (p, q):
        for u, v in EDGES:
            c.segment(at(u), at(v), color="muted" if (0, 0, 0) in (u, v) else "ink", width=style.CTRL,
                      dash="dashed" if (0, 0, 0) in (u, v) else "solid")
        for v in V:
            c.point(at(v), hollow=v == (0, 0, 0), r=2.4)
        c.label(at((0, 0, 0)), "0", pos="above right", size="footnotesize")
        c.label(at((1, 0, 0)), "e_1", pos="below left", size="footnotesize")
        c.label(at((0, 1, 0)), "e_2", pos="right", size="footnotesize")
        c.label(at((0, 0, 1)), "e_3", pos="above left", size="footnotesize")
