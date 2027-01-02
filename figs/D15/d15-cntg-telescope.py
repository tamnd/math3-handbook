"""D15, Chapter 10, fig:cntg-telescope. The chain of edges G_0, ..., G_6 for K_4 and its ratios.

The program adds the edges of K_4 in the order 12, 13, 14, 23, 24, 34 and counts the matchings of each graph G_i by
listing all sets of edges. It checks the counts 1, 2, 3, 4, 6, 8, 10, that each ratio rho_i = |M(G_{i-1})|/|M(G_i)|
is at least 1/2 (prop:cntg-matching-ratios), and that the product of the ratios is exactly 1/10.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

V = [1, 2, 3, 4]
ORDER = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def matchings(es):
    out = 0
    for k in range(len(es) + 1):
        for sub in itertools.combinations(es, k):
            seen = [v for e in sub for v in e]
            out += len(seen) == len(set(seen))
    return out


COUNTS = [matchings(ORDER[:i]) for i in range(7)]
assert COUNTS == [1, 2, 3, 4, 6, 8, 10]
RHO = [Fraction(COUNTS[i - 1], COUNTS[i]) for i in range(1, 7)]
assert all(r >= Fraction(1, 2) for r in RHO)
prod = Fraction(1)
for r in RHO:
    prod *= r
assert prod == Fraction(1, 10)

POS = {1: (0.0, 0.8), 2: (0.8, 0.8), 3: (0.8, 0.0), 4: (0.0, 0.0)}
STEP = 1.75

ALT = ("Seven small drawings in a row, the graphs G_0 to G_6 on four vertices at the corners of a square: 1 at the "
       "top left, 2 at the top right, 3 at the bottom right and 4 at the bottom left. G_0 has no edges, and each "
       "next graph adds one edge, in the order 12, 13, 14, 23, 24, 34; the new edge is drawn thick and in colour. "
       "Under the graphs are their numbers of matchings: 1, 2, 3, 4, 6, 8 and 10. An arrow joins each graph to the "
       "next, and above each arrow is the ratio of the two counts: 1/2, 2/3, 3/4, 4/6, 6/8 and 8/10.")


@figure("d15-cntg-telescope", size=(FULL, 1.3), alt=ALT)
def draw(c):
    for i in range(7):
        ox = i * STEP
        p = {v: (ox + x, y) for v, (x, y) in POS.items()}
        for j, e in enumerate(ORDER[:i]):
            new = j == i - 1
            c.segment(p[e[0]], p[e[1]], color="series1" if new else "ink",
                      width=2.0 if new else style.VECTOR)
        for v in V:
            c.point(p[v], r=1.5)
            if i == 0:
                ang = {1: 135, 2: 45, 3: -45, 4: -135}[v]
                c.text(p[v], str(v), pos=ang, size="scriptsize", gap=1.8)
        c.label((ox + 0.4, 1.05), f"G_{i}", pos="above", size="footnotesize")
        c.label((ox + 0.4, -0.2), str(COUNTS[i]), pos="below", size="footnotesize")
        if i < 6:
            r = RHO[i]
            a, b = COUNTS[i], COUNTS[i + 1]
            c.arrow((ox + 0.95, 0.4), (ox + STEP - 0.15, 0.4), color="muted", width=style.CTRL)
            c.label((ox + 0.8 + STEP / 2 - 0.4, 0.45), rf"\tfrac{{{a}}}{{{b}}}", pos="above", size="footnotesize")
            assert Fraction(a, b) == r
