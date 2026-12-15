"""D11, Chapter 9, fig:ogr-even-split. A graph whose vertices split into two parts with even degrees inside.

A graph on eight vertices with 14 edges; six of its vertices have odd degree. The vertices split into the parts
A = {1, 2, 4, 7} on the left and B = {0, 3, 5, 6} on the right. Inside each part every vertex has degree 2, an even
number. The edges between the parts are dashed. The method: the program finds the split by the induction in the
proof of Gallai's theorem (remove a vertex of odd degree, complement the edges among its neighbours, split the rest,
put the vertex back on the side where it has an even number of neighbours), and checks the degrees inside both parts.
"""

import itertools

from mhb.figlib import FULL, figure, tint

N = 8
EDGES = {frozenset(e) for e in [(0, 1), (0, 5), (0, 6), (0, 7), (1, 4), (1, 7), (2, 3), (2, 4), (2, 7), (3, 4),
                                (3, 5), (3, 6), (3, 7), (6, 7)]}
DEG = [sum(1 for e in EDGES if v in e) for v in range(N)]
assert DEG == [4, 3, 3, 5, 3, 2, 3, 5]


def gallai(vs, E):
    vs = list(vs)
    deg = {v: sum(1 for e in E if v in e) for v in vs}
    odd = [v for v in vs if deg[v] % 2]
    if not odd:
        return set(vs), set()
    v = odd[0]
    nb = {u for e in E if v in e for u in e if u != v}
    E2 = {e for e in E if v not in e}
    for a, b in itertools.combinations(sorted(nb), 2):
        E2 ^= {frozenset((a, b))}
    A, B = gallai([u for u in vs if u != v], E2)
    return (A | {v}, B) if len(nb & A) % 2 == 0 else (A, B | {v})


A, B = gallai(range(N), EDGES)
if 1 not in A:
    A, B = B, A
assert A == {1, 2, 4, 7} and B == {0, 3, 5, 6}
for part in (A, B):
    for v in part:
        assert sum(1 for e in EDGES if v in e and e <= part) % 2 == 0

POS = {v: (1.2 * x, 1.2 * y) for v, (x, y) in {1: (1.0, 1.0), 2: (0.0, 0.0), 4: (0.0, 1.0), 7: (0.5, 0.5),
                                                0: (2.6, 1.0), 3: (3.1, 0.0), 5: (3.6, 1.0), 6: (2.6, 0.5)}.items()}
ALT = ("Eight numbered dots. On the left, the dots 1, 4, 2 and 7 form a closed path of four coloured edges; on the "
       "right, the dots 0, 5, 3 and 6 form a closed path of four edges in a second colour. Six dashed grey edges "
       "cross between the two groups. Every dot has two edges of its own colour.")


@figure("d11-ogr-even-split", size=(FULL, 1.9), alt=ALT)
def even_split(c):
    for e in EDGES:
        a, b = sorted(e)
        if e <= A:
            c.segment(POS[a], POS[b], color="series1", width=1.6)
        elif e <= B:
            c.segment(POS[a], POS[b], color="series2", width=1.6)
        else:
            c.segment(POS[a], POS[b], color=tint("ink", 0.5), width=0.6, dash="dashed")
    for v, p in POS.items():
        c.point(p, label=str(v), pos="auto", r=2.4)
    c.text((0.6, -0.45), "$A$", size="footnotesize")
    c.text((3.7, -0.45), "$B$", size="footnotesize")
