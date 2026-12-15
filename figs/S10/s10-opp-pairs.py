"""S10, Chapter 2, fig:opp-pairs. Three pairs of opposites, 1.5 and -1.5, 4 and -4, 6 and -6, each joined by a
dashed arch over 0: the two numbers of a pair are at the same distance from 0."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import mirror, nf, signed_line

U = 0.4
PAIRS = [Fraction(3, 2), 4, 6]


@figure("s10-opp-pairs", size=(FULL, 1.9), alt="A number line from -7 to 7. Dashed arches join 1.5 with -1.5, 4 with -4 and 6 with -6, each arch centred on 0.")
def pairs(c):
    X = signed_line(c, -7, 7, unit=U)
    for v in PAIRS:
        mirror(c, X, v, rise=0.25 + 0.12 * float(v), color="accent")
    for v in (Fraction(3, 2), -Fraction(3, 2)):
        c.path([(X(v), -0.08), (X(v), -0.5)], color="muted", width=0.4)
        c.label((X(v), -0.5), nf(v), pos="below", size="footnotesize", gap=1.5)
