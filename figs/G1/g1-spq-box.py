"""G1, Chapter 3, fig:spq-box. The diagonal map into R^omega is not continuous for the box topology.

The box B = prod (-1/n, 1/n) is open in the box topology and holds the point 0 = d(0), where d(t) = (t, t, t, ...).
For t = 0.3 the point d(t) lies in the interval (-1/n, 1/n) exactly when n < 1/t, that is for n <= 3, and it leaves
the box at n = 4. The program checks this for n <= 12. The heights are drawn 2.5 times larger than the widths. Since each t != 0 fails at some n, the preimage of B under d is
{0}, which is not open in R.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

T = Fraction(3, 10)
NMAX = 12
VS = 2.5
inside = [n for n in range(1, NMAX + 1) if T < Fraction(1, n)]
assert inside == list(range(1, 4))
ALT = ("Twelve vertical lines numbered 1 to 12. On line n a thick interval from -1/n to 1/n is marked, so the "
       "intervals shrink from left to right. A row of dots at the height 0.3 crosses all the lines: the dots on lines "
       "1 to 3 sit inside the intervals and are filled, and the dots from line 4 on lie above the intervals and are "
       "hollow.")


@figure("g1-spq-box", size=(FULL, 2.0), alt=ALT)
def box(c):
    c.view(-0.6, NMAX + 1.6, -VS - 0.35, VS + 0.2)
    c.segment((0.5, 0), (NMAX + 0.5, 0), color="light", width=0.5)
    for n in range(1, NMAX + 1):
        c.segment((n, -VS * 1.05), (n, VS * 1.05), color="muted", width=0.5)
        c.segment((n, -VS / n), (n, VS / n), color="accent", width=2.6)
        c.point((n, VS * float(T)), r=1.5, hollow=n not in inside)
        c.label((n, -VS * 1.05), str(n), pos="below", size="footnotesize", gap=3)
    c.label((NMAX + 0.5, VS * float(T)), "d(0.3)", pos="right", size="footnotesize", gap=2)
    c.label((0.5, 0), "0", pos="left", size="footnotesize", gap=2)
