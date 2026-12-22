"""D4, Chapter 11, fig:drnd-opening. The method of conditional expectations finds a largest cut of the Petersen graph.

The Petersen graph has the outer cycle 0-1-2-3-4, the spokes i-(i+5) and the inner cycle 5-7-9-6-8. The method
places the vertices in the order 0, 1, ..., 9. Each vertex goes to the side opposite to most of its placed neighbors,
and a tie goes to side 0, drawn light, as MaxCut in examples/D4/derandom does. After step j the conditional mean of
the cut size counts each edge with both ends placed as 1 if it is cut and 0 if not, and every other edge as 1/2. The
program checks that the mean starts at 7.5, never falls, and ends at the 12 cut edges, and, by trying all 2^10 sides,
that no cut has more than 12 edges.
"""

from fractions import Fraction
from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

N = 10
EDGES = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
INNER = [5, 7, 9, 6, 8]
EDGES += [(INNER[i], INNER[(i + 1) % 5]) for i in range(5)]
ADJ = {v: [] for v in range(N)}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)

SIDE = {}
MEANS = []


def mean():
    m = Fraction(0)
    for u, v in EDGES:
        if u in SIDE and v in SIDE:
            m += 1 if SIDE[u] != SIDE[v] else 0
        else:
            m += Fraction(1, 2)
    return m


MEANS.append(mean())
for v in range(N):
    ones = sum(1 for w in ADJ[v] if SIDE.get(w) == 1)
    zeros = sum(1 for w in ADJ[v] if SIDE.get(w) == 0)
    SIDE[v] = 1 if zeros > ones else 0
    MEANS.append(mean())
CUT = [(u, v) for u, v in EDGES if SIDE[u] != SIDE[v]]
BEST = max(sum(1 for u, v in EDGES if s[u] != s[v]) for s in product((0, 1), repeat=N))

assert len(EDGES) == 15 and all(len(ADJ[v]) == 3 for v in range(N))
assert MEANS[0] == Fraction(15, 2) and MEANS[-1] == len(CUT) == 12 == BEST
assert all(a <= b for a, b in zip(MEANS, MEANS[1:]))
assert [SIDE[v] for v in range(N)] == [0, 1, 0, 1, 0, 1, 0, 0, 0, 1]
assert [float(m) for m in MEANS] == [7.5, 7.5, 8, 8.5, 9, 9, 9.5, 10, 10, 10.5, 12]

ALT = ("Two panels. (a) The Petersen graph, an outer pentagon joined by five spokes to an inner five-pointed star. "
       "The vertices carry the numbers 0 to 9; six are drawn light and four dark. The 12 edges between a light and "
       "a dark vertex are thick; the 3 other edges are thin. (b) A step plot of the conditional mean of the cut size "
       "against the number of placed vertices, from 0 to 10. It starts at 7.5, never falls, and ends at 12.")


def pos(v):
    r, k = (1.0, v) if v < 5 else (0.5, v - 5)
    a = pi / 2 + 2 * pi * k / 5
    return (r * cos(a), r * sin(a))


@figure("d4-drnd-opening", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    for u, v in EDGES:
        if (u, v) in CUT:
            a.segment(pos(u), pos(v), color="accent", width=1.6)
        else:
            a.segment(pos(u), pos(v), color="muted", width=0.6)
    for v in range(N):
        a.point(pos(v), color="ink", hollow=SIDE[v] == 0, r=3.2)
        out = 1.0 if v < 5 else 0.5
        p = pos(v)
        place = "above" if p[1] > 0.3 * out else "below" if p[1] < -0.3 * out else "left" if p[0] < 0 else "right"
        if v >= 5:
            place = {5: "right", 6: "above", 7: "below", 8: "below", 9: "above"}[v]
        a.label(p, str(v), pos=place, size="scriptsize", gap=3.5)
    a.caption = "the cut"
    b.axes(0, 10.4, 6, 12.8, xlabel="j", ylabel="", xticks=list(range(0, 11, 2)), yticks=[6, 8, 10, 12],
           origin=(0, 6), zero="")
    b.segment((0, 12), (10.4, 12), color="light", width=style.GRID)
    pts = []
    for j, m in enumerate(MEANS):
        pts.append((j, float(m)))
        if j < N:
            pts.append((j + 1, float(m)))
    b.polyline(pts, color="accent", width=style.CURVE)
    for j, m in enumerate(MEANS):
        b.point((j, float(m)), color="accent", r=1.6)
    b.caption = "the conditional mean"
