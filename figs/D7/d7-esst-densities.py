"""D7, Chapter 2, fig:esst-densities. Known Turán densities for k = 2 and k = 3 in the interval from 0 to 1.

The method: the upper line has the values 1 - 1/r for r = 1, ..., 12, which are all densities of graphs up to 11/12. The
lower line has four of the proved values, 0, 2/9, 4/9 and 3/4, and the interval from 5/9 to 0.5617 for four vertices
and all triples. The shaded parts are the first gaps. The program checks the ends k!/k^k of the gaps.
"""

from fractions import Fraction as F
from math import factorial

from mhb.figlib import FULL, figure

GAP = {k: F(factorial(k), k ** k) for k in (2, 3)}
assert GAP == {2: F(1, 2), 3: F(2, 9)}
TOP = [1 - F(1, r) for r in range(1, 13)]
LOW = [F(0), F(2, 9), F(4, 9), F(3, 4)]
OPEN = (F(5, 9), F(5617, 10000))
assert TOP[1] == GAP[2] and LOW[1] == GAP[3] and OPEN[0] < F(561666, 10 ** 6) < OPEN[1]

ALT = ("Two horizontal lines from 0 to 1. The upper one has dots at 0, 1/2, 2/3, 3/4 and further ones that crowd "
       "towards 1, and the part from 0 to 1/2 is shaded. The lower one has dots at 0, 2/9, 4/9 and 3/4, a short thick "
       "mark a little above 5/9, and the part from 0 to 2/9 is shaded.")


@figure("d7-esst-densities", size=(FULL, 1.7), aspect="auto", alt=ALT)
def densities(c):
    for y, k, pts in ((1, 2, TOP), (0, 3, LOW)):
        g = float(GAP[k])
        c.region([(0, y - 0.13), (g, y - 0.13), (g, y + 0.13), (0, y + 0.13)], color="muted")
        c.segment((0, y), (1, y), color="ink", width=0.8)
        c.segment((1, y - 0.07), (1, y + 0.07), color="ink", width=0.8)
        c.label((1, y - 0.1), "1", pos="below", size="footnotesize")
        c.label((-0.03, y), f"k = {k}", pos="left", size="footnotesize")
        for p in pts:
            c.point((float(p), y), color="accent", r=2.0)
        for p in pts[:4]:
            name = str(p.numerator) if p.denominator == 1 else rf"\frac{{{p.numerator}}}{{{p.denominator}}}"
            c.label((float(p), y - 0.1), name, pos="below", size="footnotesize")
    c.segment((float(OPEN[0]), 0), (float(OPEN[1]), 0), color="accent", width=5)
    c.label((float(OPEN[0]), 0.12), r"\pi(K_4^{(3)})", pos="above", size="footnotesize")
