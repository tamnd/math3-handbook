"""A3, Chapter 6, fig:alt-icosahedron-classes. The rotation axes of an icosahedron and the classes of A_5.

The 12 vertices of the icosahedron are (0, +-1, +-g), (+-1, +-g, 0), (+-g, 0, +-1) with g the golden ratio. The
program finds the 30 edges (the pairs at the least distance) and the 20 faces (the triangles of edges), and so the
axes: 6 through opposite vertices, 10 through the centres of opposite faces, 15 through the midpoints of opposite
edges. Each vertex axis gives 4 turns by multiples of 2 pi / 5, each face axis 2 turns by a third, each edge axis 1
half turn: 1 + 24 + 20 + 15 = 60 rotations. The 24 turns by a fifth fall into two classes of 12: the turns by
2 pi / 5 or 8 pi / 5, and those by 4 pi / 5 or 6 pi / 5. The left panel draws the solid seen from a direction in
general position, with one axis of each kind; the right panel lists the classes.
"""

import itertools
import math

from mhb.figlib import FULL, figure

G = (1 + 5 ** 0.5) / 2
V = []
for a, b in itertools.product((1, -1), repeat=2):
    V += [(0, a, b * G), (a, b * G, 0), (b * G, 0, a)]
assert len(V) == 12


def d2(p, q):
    return sum((x - y) ** 2 for x, y in zip(p, q))


E = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(d2(V[i], V[j]) - 4) < 1e-9]
F = [t for t in itertools.combinations(range(12), 3)
     if all((min(a, b), max(a, b)) in E for a, b in itertools.combinations(t, 2))]
assert len(E) == 30 and len(F) == 20
assert 1 + 4 * (12 // 2) + 2 * (20 // 2) + 1 * (30 // 2) == 60


def rot(p, ax, ay):
    x, y, z = p
    x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
    y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
    return (x, y, z)


AX, AY = 0.35, 0.5
W = [rot(p, AX, AY) for p in V]


def front(face):
    a, b, c = (W[i] for i in face)
    u = [b[k] - a[k] for k in range(3)]
    v = [c[k] - a[k] for k in range(3)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    centre = [(a[k] + b[k] + c[k]) / 3 for k in range(3)]
    if sum(n[k] * centre[k] for k in range(3)) < 0:
        n = tuple(-x for x in n)
    return n[2] > 0


VISIBLE = {e for f in F if front(f) for e in itertools.combinations(sorted(f), 2)}


def P(p):
    return (p[0], p[1])


ALT = ("Left: an icosahedron drawn with its hidden edges dashed, and three axes through its centre: one through two "
       "opposite vertices, one through the centres of two opposite faces, and one through the midpoints of two "
       "opposite edges. Right: a list of the rotations by kind: the identity, 1; 15 half turns about the 15 edge "
       "axes; 20 turns by a third about the 10 face axes; 12 turns by plus or minus a fifth and 12 by plus or minus "
       "two fifths about the 6 vertex axes.")

ROWS = [("1", "identity"), ("15", "half turns, edge axes"), ("20", "turns by a third, face axes"),
        ("12", r"turns by $\pm 2\pi/5$, vertex axes"), ("12", r"turns by $\pm 4\pi/5$, vertex axes")]


@figure("a3-alt-icosahedron-classes", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def icosahedron(a, b):
    for i, j in E:
        vis = (i, j) in VISIBLE
        a.segment(P(W[i]), P(W[j]), color="ink" if vis else "muted", width=0.7 if vis else 0.4,
                  dash="solid" if vis else "dashed")
    def ang(p):
        return math.degrees(math.atan2(p[1], p[0])) % 180

    def gap(x, y):
        d = abs(x - y) % 180
        return min(d, 180 - d)

    def long(p):                                   # projected length relative to the length in space
        return math.hypot(p[0], p[1]) / math.sqrt(sum(x * x for x in p))

    v0 = max(range(12), key=lambda k: W[k][1])
    vp = W[v0]
    centres = [[sum(W[i][k] for i in f) / 3 for k in range(3)] for f in F]
    fp = max((q for q in centres if long(q) > 0.8), key=lambda q: gap(ang(q), ang(vp)))
    mids = [[(W[i][k] + W[j][k]) / 2 for k in range(3)] for i, j in E]
    ep = max((q for q in mids if long(q) > 0.8), key=lambda q: min(gap(ang(q), ang(vp)), gap(ang(q), ang(fp))))
    assert min(gap(ang(vp), ang(fp)), gap(ang(vp), ang(ep)), gap(ang(fp), ang(ep))) > 25
    for p, colour, lab in [(vp, "series1", "5"), (fp, "series2", "3"), (ep, "series3", "2")]:
        k = 2.4 / math.sqrt(sum(x * x for x in p))  # the axis runs out to the distance 2.4 on both sides
        q, r = tuple(-k * x for x in p), tuple(k * x for x in p)
        a.segment(P(q), P(r), color=colour, width=1.0)
        a.label(P(r), lab, pos="auto", color=colour, size="footnotesize")
    a.caption = "an axis of each kind"
    for k, (n, words) in enumerate(ROWS):
        y = -0.5 * k
        b.label((0, y), n, pos="left", size="footnotesize")
        b.text((0.2, y), words, pos="right", size="footnotesize")
    b.segment((-0.6, -0.5 * len(ROWS) + 0.2), (4.2, -0.5 * len(ROWS) + 0.2), color="muted", width=0.5)
    b.label((0, -0.5 * len(ROWS) - 0.05), "60", pos="left", size="footnotesize")
    b.text((0.2, -0.5 * len(ROWS) - 0.05), "rotations in all", pos="right", size="footnotesize")
    b.caption = "the rotations by kind"
