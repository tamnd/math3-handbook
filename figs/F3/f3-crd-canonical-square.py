"""F3, Chapter 6, fig:crd-canonical-square. The predecessors of a pair in the canonical order of omega_alpha x
omega_alpha.

A pair (beta, gamma) with max(beta, gamma) = delta has all its predecessors in the square (delta + 1) x (delta + 1).
When delta < omega_alpha this square has size |delta + 1| squared, smaller than aleph_alpha by the induction
hypothesis. The program draws the big square, the pair and the small square, and checks that the pair lies on the
outer edge of the small square.
"""

from mhb.figlib import FULL, figure, tint

BIG = 4.0
DELTA = 2.4
PAIR = (1.5, DELTA)
assert max(PAIR) == DELTA < BIG

ALT = ("A large square with sides labelled omega_alpha. In its lower left corner a smaller shaded square with sides "
       "delta + 1. A dot on the top edge of the small square is the pair (beta, gamma) with max(beta, gamma) = delta. "
       "The shaded square holds all the pairs that come before it in the canonical order.")


@figure("f3-crd-canonical-square", size=(FULL * 0.45, 2.3), alt=ALT)
def canonical_square(c):
    c.polygon([(0, 0), (BIG, 0), (BIG, BIG), (0, BIG)], color="ink", width=0.6)
    c.polygon([(0, 0), (DELTA, 0), (DELTA, DELTA), (0, DELTA)], color="accent", width=0.6,
              fill=tint("accent", 0.85))
    c.point(PAIR, color="ink", r=2.0)
    c.label(PAIR, r"(\beta, \gamma)", pos="above", size="footnotesize")
    c.label((BIG / 2, BIG), r"\omega_\alpha", pos="above", size="footnotesize")
    c.label((BIG, BIG / 2), r"\omega_\alpha", pos="right", size="footnotesize")
    c.label((DELTA, 0), r"\delta + 1", pos="below", size="footnotesize", color="accent")
    c.label((0, DELTA), r"\delta + 1", pos="left", size="footnotesize", color="accent")
