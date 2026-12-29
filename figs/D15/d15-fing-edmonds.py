"""D15, Chapter 4, fig:fing-edmonds. K_{3,3} without the edge u1 v1 and its Edmonds matrix.

The program lists the permutations sigma with u_i v_sigma(i) an edge for all i, checks that there are four of them,
and checks the four terms of det E(G) in ex:fing-edmonds-k33: -x12 x21 x33 + x12 x23 x31 + x13 x21 x32 - x13 x22 x31.
The vertex v2 sits a little to the right of the middle, and the program checks that no three edges meet in one point.
"""

from fractions import Fraction
from itertools import combinations, permutations

from mhb.figlib import FULL, figure, style

EDGES = {(i, j) for i in range(1, 4) for j in range(1, 4)} - {(1, 1)}


def sign(p):
    s = 1
    for a in range(len(p)):
        for b in range(a + 1, len(p)):
            if p[a] > p[b]:
                s = -s
    return s


TERMS = {}
for p in permutations((1, 2, 3)):
    if all((i + 1, p[i]) in EDGES for i in range(3)):
        TERMS["".join(f"{i + 1}{p[i]}" for i in range(3))] = sign(p)
assert TERMS == {"122133": -1, "122331": 1, "132132": 1, "132231": -1}

UX = {1: Fraction(0), 2: Fraction(6, 5), 3: Fraction(12, 5)}
VX = {1: Fraction(0), 2: Fraction(3, 2), 3: Fraction(12, 5)}
UY, VY = Fraction(8, 5), Fraction(0)


def meet(e, f):
    # the point where the open segments e and f cross, or None
    (x1, y1), (x2, y2) = e
    (x3, y3), (x4, y4) = f
    den = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    if den == 0:
        return None
    s = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / den
    t = ((x3 - x1) * (y2 - y1) - (y3 - y1) * (x2 - x1)) / den
    if 0 < s < 1 and 0 < t < 1:
        return (x1 + s * (x2 - x1), y1 + s * (y2 - y1))
    return None


SEGS = {(i, j): ((UX[i], UY), (VX[j], VY)) for i, j in EDGES}
HITS = {}
for e, f in combinations(sorted(SEGS), 2):
    q = meet(SEGS[e], SEGS[f])
    if q is not None:
        HITS.setdefault(q, set()).update((e, f))
assert HITS and max(len(s) for s in HITS.values()) == 2

ALT = ("On the left, a bipartite graph with u1, u2, u3 in a row on top and v1, v2, v3 in a row below. Every top vertex "
       "is joined to every bottom vertex except u1 to v1, eight edges in all. On the right, a three by three matrix. "
       "Its cell (1, 1) holds 0, and every other cell (i, j) holds the variable x i j.")


@figure("d15-fing-edmonds", size=(FULL, 1.8), aspect="equal", alt=ALT)
def draw(c):
    U = {i: (float(UX[i]), float(UY)) for i in range(1, 4)}
    V = {j: (float(VX[j]), float(VY)) for j in range(1, 4)}
    for i, j in sorted(EDGES):
        c.segment(U[i], V[j], color="series1", width=style.VECTOR)
    for i in range(1, 4):
        c.point(U[i], label=f"u_{i}", pos="above", r=2.2, size="footnotesize")
        c.point(V[i], label=f"v_{i}", pos="below", r=2.2, size="footnotesize")
    x0, y0, s = 4.2, 1.95, 0.75
    for i in range(1, 4):
        for j in range(1, 4):
            cx, cy = x0 + (j - 0.5) * s, y0 - (i - 0.5) * s
            c.polygon([(cx - s / 2, cy - s / 2), (cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2),
                       (cx - s / 2, cy + s / 2)], color="muted", width=style.GRID)
            c.label((cx, cy), "0" if (i, j) not in EDGES else f"x_{{{i}{j}}}", pos="center", size="footnotesize")
