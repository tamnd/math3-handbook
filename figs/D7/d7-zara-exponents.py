"""D7, Chapter 3, fig:zara-exponents. The exponents of ten graphs on the interval from 1 to 2.

The method: the exponents are fractions from the text: 1 for a forest, 1 + 1/k for C_{2k} with k = 2, 3, 5 and for the theta
graph with three paths of length 3, 2 - 1/s for K_{s,t} with s = 2, 3 and t >= s and for s = 4, 5 with t > (s - 1)!, and 2
for a triangle.
"""

from fractions import Fraction as F
from math import factorial

from mhb.figlib import FULL, figure

EXP = [("P_4", F(1)), ("C_{10}", 1 + F(1, 5)), ("C_6", 1 + F(1, 3)), (r"\theta_{3,3}", 1 + F(1, 3)), ("C_4", 1 + F(1, 2)),
       ("K_{2,3}", 2 - F(1, 2)), ("K_{3,3}", 2 - F(1, 3)), ("K_{4,7}", 2 - F(1, 4)), ("K_{5,25}", 2 - F(1, 5)),
       ("K_3", F(2))]
assert len(EXP) == 10 and 7 > factorial(3) and 25 > factorial(4)
VALUES = sorted({e for _, e in EXP})
assert VALUES == [F(1), F(6, 5), F(4, 3), F(3, 2), F(5, 3), F(7, 4), F(9, 5), F(2)]

ALT = ("A segment from 1 to 2 with dots at 1, 6/5, 4/3, 3/2, 5/3, 7/4, 9/5 and 2. Above the dots are the names of ten graphs: "
       "the path with 4 vertices, the cycles of length 10, 6 and 4, a theta graph, four complete bipartite graphs and the "
       "triangle.")


@figure("d7-zara-exponents", size=(FULL, 1.35), aspect="auto", alt=ALT)
def exponents(c):
    c.segment((1, 0), (2, 0), color="ink", width=1.0)
    for e in VALUES:
        x = float(e)
        names = [g for g, v in EXP if v == e]
        high = 0.55 if e == F(7, 4) else 0.0
        if high:
            c.segment((x, 0), (x, 1.05), color="muted", dash="dashed", width=0.5)
        c.point((x, 0), r=2.4, color="accent")
        for i, g in enumerate(names):
            c.label((x, 0.5 + 0.55 * i + 1.3 * high), g, pos="center", size="footnotesize")
        t = str(e.numerator) if e.denominator == 1 else rf"\frac{{{e.numerator}}}{{{e.denominator}}}"
        c.label((x, -0.55), t, pos="center", size="footnotesize", color="muted")
