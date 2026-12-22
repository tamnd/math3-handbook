"""A7, Chapter 12, fig:flt-faithful. Spec Q -> Spec Z hits only the generic point.

The fibre over (p) is the spectrum of Q/pQ. The program checks for the primes drawn that p is invertible in Q, so that
pQ = Q and the fibre is empty, and that an integer that lies in the zero ideal of Q is 0.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure

PRIMES = (2, 3, 5, 7, 11)
for p in PRIMES:
    assert p * Fraction(1, p) == 1
assert [n for n in range(-50, 51) if Fraction(n) == 0] == [0]

ALT = ("Two horizontal levels. On top, Spec Q with one filled dot (0). Below, the line of Spec Z with the filled dot (0) at the "
       "left and the hollow dots (2), (3), (5), (7), (11), followed by three dots. A vertical arrow goes from the upper dot "
       "to the lower dot (0).")


@figure("a7-flt-faithful", size=(WIDE * 0.75, 1.8), alt=ALT)
def faithful(c):
    c.point((0, 1.5), "(0)", pos="above", color="accent", r=2.6, size="footnotesize")
    c.label((6.9, 1.5), r"\operatorname{Spec} \mathbb{Q}", pos="right", size="footnotesize")
    c.segment((-0.4, 0), (6.6, 0), color="muted", width=0.7)
    c.arrow((0, 1.32), (0, 0.2), color="accent", width=0.9)
    c.point((0, 0), color="accent", r=2.6)
    c.label((0, -0.08), "(0)", pos="below", size="footnotesize")
    for i, p in enumerate(PRIMES, 1):
        c.point((i, 0), color="ink", hollow=True, r=2.4)
        c.label((i, -0.08), f"({p})", pos="below", size="footnotesize")
    c.label((6, -0.08), r"\dots", pos="below", size="footnotesize")
    c.label((6.9, 0), r"\operatorname{Spec} \mathbb{Z}", pos="right", size="footnotesize")
