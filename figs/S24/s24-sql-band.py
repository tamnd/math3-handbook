"""S24, Chapter 8, fig:sql-band (02-sql-tends.md).

The definition of a limit as a game. The sequence a_n = (2n + 1)/(n + 3) has the limit 2, and |a_n - 2| = 5/(n + 3).
For the tolerance 0.1 the band from 1.9 to 2.1 is shaded. The term a_47 = 95/50 = 1.9 is on its edge, and from
N = 48 on every dot lies inside the band.
"""
from fractions import Fraction

from mhb.figlib import WIDE, figure

A = {n: Fraction(2 * n + 1, n + 3) for n in range(1, 81)}
assert all(abs(2 - A[n]) == Fraction(5, n + 3) for n in A)
assert A[47] == Fraction(19, 10) and all(abs(A[n] - 2) < Fraction(1, 10) for n in range(48, 81))

ALT = ("Axes with n from 0 to 80 and the height from 0 to 2.4. A shaded band between the heights 1.9 and 2.1 with a "
       "dashed line at 2 in its middle. Dots start at 0.75 for n = 1 and rise towards 2. A vertical dashed line at "
       "n = 48 is labelled N; every dot to its right lies inside the band.")


@figure("s24-sql-band", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def band(c):
    c.axes(0, 82, 0, 2.4, xlabel="n", ylabel="a_n", xticks=[20, 40, 60, 80], yticks=[1, 2], over=0.3)
    c.region([(0, 1.9), (82, 1.9), (82, 2.1), (0, 2.1)], color="accent")
    c.segment((0, 2), (82, 2), color="muted", dash="dashed")
    c.segment((48, 0), (48, 2.3), color="muted", dash="dashed")
    c.label((48, 0), "N = 48", pos="below", size="footnotesize")
    c.label((82, 2.1), "2 + 0.1", pos="above left", size="footnotesize")
    c.label((82, 1.9), "2 - 0.1", pos="below left", size="footnotesize")
    for n, a in A.items():
        c.point((n, float(a)), color="accent" if n >= 48 else "ink", r=1.2)
