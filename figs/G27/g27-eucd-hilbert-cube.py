"""G27, Chapter 6, fig:eucd-hilbert-cube. The faces of the Hilbert cube Q and the partitions L_i = {s_i = 1/2}.

Left: the cube I_3 inside Q, in an oblique projection P(x, y, z) = (1.6x + 0.7y, 1.6z + 0.45y). The faces A_1, B_1
(left, right) and A_3, B_3 (bottom, top) carry labels; A_2 and B_2 are the front and the back. The outlines of the
three middle planes s_i = 1/2 are drawn in the accent colour, and they meet at the centre c_3. Right: a point s of Q
drawn as its sequence of coordinates: column i is a copy of I, the bottom line is where s lies in A_i and the top
line where s lies in B_i. The dashed line is the level 1/2 of the partitions L_i. Filled dots: the point c_4, with
s_i = 1/2 for i <= 4 and s_i = 0 after; hollow dots: the point c with all s_i = 1/2, which lies on every L_i. The
program checks that each label keeps a distance of at least 0.24 from every drawn segment.
"""

import math

from mhb.figlib import FULL, figure


def P(x, y, z):
    return (1.6 * x + 0.7 * y, 1.6 * z + 0.45 * y)


CORNERS = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
HIDDEN_CORNER = (0, 1, 0)
EDGES = [(a, b) for a in CORNERS for b in CORNERS if a < b and sum(abs(u - v) for u, v in zip(a, b)) == 1]
assert len(EDGES) == 12
SOLID = [e for e in EDGES if HIDDEN_CORNER not in e]
DASHED = [e for e in EDGES if HIDDEN_CORNER in e]
assert len(SOLID) == 9 and len(DASHED) == 3


def middle_plane(i):
    """The outline of the plane s_i = 1/2 in I_3, as four corners."""
    out = []
    for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
        q = [u, v]
        q.insert(i, 0.5)
        out.append(P(*q))
    return out


PLANES = [middle_plane(i) for i in range(3)]
CENTRE = P(0.5, 0.5, 0.5)

X0, DX, H, NCOL, K = 3.4, 0.25, 1.8, 12, 4
COLS = [X0 + DX * i for i in range(1, NCOL + 1)]
C_PTS = [(x, H / 2) for x in COLS]
C4_PTS = [(x, H / 2 if i < K else 0.0) for i, x in enumerate(COLS)]

SEGS = [(P(*a), P(*b)) for a, b in EDGES]
for pl in PLANES:
    SEGS += [(pl[k], pl[(k + 1) % 4]) for k in range(4)]
SEGS += [((x, 0.0), (x, H)) for x in COLS]
SEGS += [((COLS[0], 0.0), (COLS[-1], 0.0)), ((COLS[0], H), (COLS[-1], H)), ((COLS[0], H / 2), (COLS[-1], H / 2))]

LABELS = {
    "A_1": (-0.3, 0.8), "B_1": (2.6, 1.05), "A_3": (1.15, -0.3), "B_3": (1.15, 2.35),
    "0": (COLS[0] - 0.3, 0.0), "1": (COLS[0] - 0.3, H), r"\tfrac12": (COLS[0] - 0.33, H / 2),
    "c": (COLS[-1] + 0.32, H / 2), "c_4": (COLS[-1] + 0.36, 0.0),
    "s_1": (COLS[0], -0.3), "s_4": (COLS[K - 1], -0.3), "s_{12}": (COLS[-1], -0.3),
}


def seg_dist(q, a, b):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((q[0] - ax) * dx + (q[1] - ay) * dy) / (dx * dx + dy * dy)))
    return math.dist(q, (ax + t * dx, ay + t * dy))


for name, q in LABELS.items():
    d = min(seg_dist(q, a, b) for a, b in SEGS)
    assert d >= 0.24, (name, d)
# the centre lies on all three middle planes: it is the mean of each outline
for pl in PLANES:
    m = (sum(p[0] for p in pl) / 4, sum(p[1] for p in pl) / 4)
    assert math.dist(m, CENTRE) < 1e-12

ALT = ("Two drawings side by side. Left: a cube drawn in perspective, with labels A_1 and B_1 at its left and right "
       "faces and A_3 and B_3 at its bottom and top faces; the outlines of its three middle planes meet at a dot in "
       "the centre. Right: twelve vertical unit segments in a row, with a bottom line marked 0, a top line marked 1 "
       "and a dashed line at one half. Hollow dots on the dashed line in every column form the point c; filled dots "
       "on the dashed line in the first four columns and on the bottom line after them form the point c_4.")


@figure("g27-eucd-hilbert-cube", size=(FULL * 0.9, 2.4), panels=1, alt=ALT)
def plot(c):
    for pl in PLANES:
        c.polygon(pl, color="accent", width=0.8)
    for a, b in SOLID:
        c.segment(P(*a), P(*b), color="ink", width=0.9)
    for a, b in DASHED:
        c.helper(P(*a), P(*b))
    c.point(CENTRE, color="accent", r=2.0)
    for x in COLS:
        c.construction((x, 0.0), (x, H))
    c.segment((COLS[0], 0.0), (COLS[-1], 0.0), color="ink", width=0.9)
    c.segment((COLS[0], H), (COLS[-1], H), color="ink", width=0.9)
    c.path([(COLS[0], H / 2), (COLS[-1], H / 2)], color="accent", width=0.9, dash="dashed")
    for q in C_PTS:
        c.point(q, color="accent", hollow=True, r=2.6)
    for q in C4_PTS:
        c.point(q, color="ink", r=1.5)
    for name, q in LABELS.items():
        c.label(q, name, pos="center", color="accent" if name == "c" else "ink")
    c.view(-0.7, COLS[-1] + 0.7, -0.55, 2.55)
