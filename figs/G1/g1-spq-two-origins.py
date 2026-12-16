"""G1, Chapter 3, fig:spq-two-origins. The line with two origins.

(a) Two copies of R, drawn one above the other, with each point x != 0 of the lower line glued to the point x of the
upper line (the dotted links); the two origins 0_1 and 0_2 are not glued. (b) The quotient: one line with the origin
doubled. Each neighbourhood of 0_1 and each neighbourhood of 0_2 holds the points 1/n for large n, so the two origins
have no disjoint neighbourhoods, and the sequence 1/n converges to both. The program checks that 1/n lies in the
intervals (-e, e) for n > 1/e, for e = 0.4 and e = 0.2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

NS = range(2, 9)
for e in (Fraction(2, 5), Fraction(1, 5)):
    assert all(Fraction(1, n) < e for n in NS if n > 1 / e)
SC = 2.0                                  # the drawn length of one unit
ALT = ("Two panels. (a) Two horizontal lines, one above the other, each with a hollow gap at 0 filled by its own dot, "
       "0_1 on the upper line and 0_2 on the lower one; dotted vertical links join points with the same coordinate, "
       "except at 0. (b) One line with two dots at 0, one just above and one just below the line, and dots at the "
       "points 1/n that crowd towards 0 from the right.")


@figure("g1-spq-two-origins", size=(FULL, 1.7), panels=2, alt=ALT)
def two_origins(a, b):
    for c in (a, b):
        c.view(-1.25 * SC, 1.25 * SC, -0.75, 0.75)
    for y, name in ((0.4, "0_1"), (-0.4, "0_2")):
        a.segment((-1.2 * SC, y), (1.2 * SC, y), color="ink", width=0.9)
        a.point((0, y), r=1.8, color="accent")
        a.label((0, y), name, pos="above" if y > 0 else "below", size="footnotesize", color="accent", gap=3)
    for k in range(-5, 6):
        if k:
            x = 0.22 * k * SC
            a.segment((x, 0.36), (x, -0.36), color="muted", width=0.5, dash="dotted")
    b.segment((-1.2 * SC, 0), (1.2 * SC, 0), color="ink", width=0.9)
    b.point((0, 0), r=2.0, color="white")
    b.point((0, 0.13), r=1.8, color="accent")
    b.point((0, -0.13), r=1.8, color="accent")
    b.label((0, 0.13), "0_1", pos="above", size="footnotesize", color="accent", gap=3)
    b.label((0, -0.13), "0_2", pos="below", size="footnotesize", color="accent", gap=3)
    for n in NS:
        b.point((SC / n, 0), r=1.5)
    b.label((SC / 2, 0), r"\tfrac12", pos="above", size="footnotesize", gap=3)
