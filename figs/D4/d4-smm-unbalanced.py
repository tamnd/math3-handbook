"""D4, Chapter 3, fig:smm-unbalanced. A graph whose mean count misleads, and its densest part.

Panel (a) draws the graph H of prop:smm-unbalanced: a K_4 on the vertices 1, 2, 3, 4 and a fifth vertex joined to 1.
It has 5 vertices and 7 edges, density 7/5, while its subgraph K_4 has density 6/4 = 3/2. Panel (b) takes
p = n^(-a) and draws the exponents of n in the means, 5 - 7a for the copies of H and 4 - 6a for the copies of K_4,
for a from 0.6 to 0.8. The band 2/3 < a < 5/7 is where the first exponent is positive and the second is negative.
The program checks the counts of vertices and edges, the densities in exact fractions, and the ends of the band.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure

POS = {1: (0, 0), 2: (-0.9, 0.9), 3: (-1.8, 0), 4: (-0.9, -0.9), 5: (1.1, 0)}
EDGES = [e for e in combinations((1, 2, 3, 4), 2)] + [(1, 5)]
assert len(POS) == 5 and len(EDGES) == 7
DENS_H, DENS_K4 = Fraction(len(EDGES), 5), Fraction(6, 4)
assert DENS_H == Fraction(7, 5) < DENS_K4 == Fraction(3, 2)
LO, HI = Fraction(4, 6), Fraction(5, 7)
assert 4 - 6 * LO == 0 and 5 - 7 * HI == 0 and LO < HI
assert 5 - 7 * Fraction(7, 10) > 0 > 4 - 6 * Fraction(7, 10)

ALT = ("Two panels. (a) A graph on five vertices: four vertices on a diamond, all joined to each other and drawn "
       "thick, and a fifth vertex joined only to the right vertex of the diamond. (b) Two falling lines against a "
       "from 0.6 to 0.8: 5 - 7a and 4 - 6a, with a thin line at 0. A shaded band from 2/3 to 5/7 marks where the first line is above 0 and "
       "the second below 0.")


@figure("d4-smm-unbalanced", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.4), alt=ALT)
def unbalanced(a, b):
    for u, v in EDGES:
        if v == 5:
            a.segment(POS[u], POS[v], color="ink", width=0.8)
        else:
            a.segment(POS[u], POS[v], color="series1", width=1.6)
    for v, p in POS.items():
        a.point(p, str(v), pos={1: "above right", 2: "right", 3: "left", 4: "right", 5: "right"}[v], r=2.2)
    a.caption = "the graph $H$ and its $K_4$"
    b.region([(float(LO), -1), (float(HI), -1), (float(HI), 1), (float(LO), 1)], color="series3")
    b.axes(0.6, 0.8, -1, 1, xlabel="a", ylabel="", xticks=[0.6, 0.7, 0.8], yticks=[-1, 0, 1], origin=(0.6, -1),
           zero="")
    b.segment((0.6, 0), (0.8, 0), color="muted", width=0.5)
    b.curve([(0.6, 5 - 7 * 0.6), (0.8, 5 - 7 * 0.8)], color="series1")
    b.curve([(0.6, 4 - 6 * 0.6), (0.8, 4 - 6 * 0.8)], color="series2", dash="dashed")
    b.label((0.8, 5 - 7 * 0.8), "5 - 7a", pos="right", size="footnotesize", color="series1")
    b.label((0.8, 4 - 6 * 0.8), "4 - 6a", pos="right", size="footnotesize", color="series2")
    b.caption = "exponents of $n$ in the means"
