"""D2, Chapter 2, fig:lgv-hankel-dyck. The only family of Dyck paths that do not meet, for det(C_{i+j}) of order 4.

The graph has the points (x, y) with y >= 0 and the steps U = (1, 1) and D = (1, -1). The sources are A_i = (-2i, 0)
and the sinks B_i = (2i, 0), for i = 0, 1, 2, 3, so a path from A_i to B_j is a Dyck path of semilength i + j and the
path matrix is (C_{i+j}). The method: the program lists all families of four paths from the A's to the B's in any
order that share no point, and checks that there is one, the family of the tents U^{2i} D^{2i} from A_i to B_i; on
the line x = 0 the tents have the heights 0, 2, 4, 6.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure, style

N = 4


def dyck(s, t):
    """The paths from s to t with steps (1, 1) and (1, -1) that stay at y >= 0."""
    if s[0] == t[0]:
        return [[s]] if s == t else []
    out = []
    for d in (1, -1):
        q = (s[0] + 1, s[1] + d)
        if q[1] >= 0 and abs(t[1] - q[1]) <= t[0] - q[0]:
            out += [[s] + p for p in dyck(q, t)]
    return out


SRC = [(-2 * i, 0) for i in range(N)]
SNK = [(2 * i, 0) for i in range(N)]
FAMILIES = []
for sigma in permutations(range(N)):
    for fam in product(*[dyck(SRC[i], SNK[sigma[i]]) for i in range(N)]):
        sets = [set(p) for p in fam]
        if all(not sets[i] & sets[j] for i in range(N) for j in range(i + 1, N)):
            FAMILIES.append((sigma, fam))
assert len(FAMILIES) == 1
SIGMA, TENTS = FAMILIES[0]
assert SIGMA == tuple(range(N))
assert all(p == [(x, 2 * i - abs(x)) for x in range(-2 * i, 2 * i + 1)] for i, p in enumerate(TENTS))

ALT = ("Four nested tents drawn on a grid of diagonal steps above a base line: a single point at the origin, and "
       "three paths that go straight up and straight down, from the points -2, -4, -6 to the points 2, 4, 6 on the "
       "base line. The paths are coloured and do not touch.")


@figure("d2-lgv-hankel-dyck", size=(FULL, 1.6), alt=ALT)
def hankel_dyck(c):
    s = 0.42
    c.segment((-6.6 * s, 0), (6.6 * s, 0), color="muted", width=style.AXIS)
    c.segment((0, -0.2 * s), (0, 6.6 * s), color="muted", width=style.CTRL, dash="dashed")
    for i, p in enumerate(TENTS):
        col = f"series{i + 1}"
        pts = [(s * x, s * y) for x, y in p]
        if len(pts) > 1:
            c.polyline(pts, color=col, width=style.CURVE)
            c.point(pts[0], rf"A_{i}", pos="below", color=col, r=2.0)
            c.point(pts[-1], rf"B_{i}", pos="below", color=col, r=2.0)
        else:
            c.point(pts[0], r"A_0 = B_0", pos="below", color=col, r=2.0)
