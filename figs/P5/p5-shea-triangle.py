"""P5, Chapter 3, fig:shea-triangle. A triangle with an order of its vertices, and its three edges as three pairs.

The program lists the ordered triangles of the complete graph with 5 vertices and checks that each of the three
projections has at most 2m elements.
"""

import itertools

from mhb.figlib import FULL, figure, tint

PAIRS = list(itertools.permutations(range(5), 2))
TRIPLES = list(itertools.permutations(range(5), 3))
SHADOWS = [{(t[i], t[j]) for t in TRIPLES} for i, j in ((0, 1), (0, 2), (1, 2))]
assert len(PAIRS) == 20 and len(TRIPLES) == 60 and all(len(s) <= 20 for s in SHADOWS)
assert len(TRIPLES) ** 2 <= 20 ** 3

ALT = ("Left: a triangle with the vertices x, y and z and arrows from x to y, from x to z and from y to z. Right: a box "
       "with the point (x, y, z), and lines from it to three boxes with the pairs (x, y), (x, z) and (y, z). Each of "
       "the three boxes has the note: at most 2m.")


@figure("p5-shea-triangle", size=(0.85 * FULL, 2.0), alt=ALT)
def triangle(c):
    x, y, z = (0, 0), (1.0, 1.7), (2.0, 0)
    for p, q in ((x, y), (x, z), (y, z)):
        a = (p[0] + 0.1 * (q[0] - p[0]), p[1] + 0.1 * (q[1] - p[1]))
        b = (p[0] + 0.9 * (q[0] - p[0]), p[1] + 0.9 * (q[1] - p[1]))
        c.arrow(a, b, color="accent", width=1.1)
    c.point(x, "x", pos="left", r=2.4)
    c.point(y, "y", pos="above", r=2.4)
    c.point(z, "z", pos="right", r=2.4)
    for k, (yy, pair) in enumerate(((1.7, "(x, y)"), (0.95, "(x, z)"), (0.2, "(y, z)"))):
        c.segment((4.35, 0.95), (4.95, yy), color="ink", width=0.8)
        c.polygon([(4.95, yy - 0.26), (5.8, yy - 0.26), (5.8, yy + 0.26), (4.95, yy + 0.26)], fill=tint("accent", 0.75),
                  color="ink", width=0.7)
        c.label((5.375, yy), pair, pos="center", size="footnotesize")
        c.label((5.8, yy), "\\le 2m", pos="right", size="footnotesize", gap=5)
    c.polygon([(3.2, 0.67), (4.35, 0.67), (4.35, 1.23), (3.2, 1.23)], fill="white", color="ink", width=0.7)
    c.label((3.775, 0.95), "(x, y, z)", pos="center", size="footnotesize")
