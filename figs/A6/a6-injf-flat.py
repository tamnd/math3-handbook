"""A6, Chapter 7, fig:injf-flat. The injective map Z -> Z, x -> 2x, after tensoring with Q and with Z/2.

Top: with Q it is Q -> Q, x -> 2x. Points 0, 1/2, 1 and 3/2 of the upper line go to 0, 1, 2 and 3 of the lower line,
and distinct points stay distinct. Bottom: with Z/2 it is the zero map Z/2 -> Z/2; both 0 and 1 = 1 (x) 1 go to 0,
the arrow from 1 in the accent colour. The program checks that x -> 2x is injective on the sample points and that
2 * 1 = 0 in Z/2.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

XS = [Fr(0), Fr(1, 2), Fr(1), Fr(3, 2)]
assert len({2 * x for x in XS}) == len(XS)              # injective on Q
assert [(2 * x) % 2 for x in range(2)] == [0, 0]        # zero on Z/2

ALT = ("Two pictures, one above the other. Top: two number lines, both labelled Q. Arrows go from 0, one half, 1 "
       "and 3 halves on the upper line to 0, 1, 2 and 3 on the lower line, labelled times 2: no two arrows meet. "
       "Bottom: two copies of Z mod 2 with points 0 and 1. Both arrows go to 0, the one from 1, labelled 1 tensor "
       "1, in the accent colour, so the map is zero and not injective.")

U = 1.2


@figure("a6-injf-flat", size=(FULL, 2.9), alt=ALT)
def flat(c):
    c.segment((-0.3, 3.6), (4.0, 3.6), color="muted", width=0.6)
    c.segment((-0.3, 2.4), (4.0, 2.4), color="muted", width=0.6)
    c.label((-0.5, 3.6), r"\mathbb{Q}", pos="left")
    c.label((-0.5, 2.4), r"\mathbb{Q}", pos="left")
    for x in XS:
        c.point((U * float(x), 3.6), r=1.8)
        name = str(x) if x.denominator == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"
        c.label((U * float(x), 3.6), name, pos="above", size="scriptsize")
        c.arrow((U * float(x), 3.5), (U * float(2 * x), 2.5), width=0.6)
    for n in range(4):
        c.point((U * n, 2.4), r=1.8)
        c.label((U * n, 2.4), str(n), pos="below", size="scriptsize")
    c.label((4.3, 3.0), r"\cdot 2 \text{ is injective}", pos="right", size="footnotesize")

    c.label((-0.5, 1.2), r"\mathbb{Z}/2", pos="left")
    c.label((-0.5, 0.0), r"\mathbb{Z}/2", pos="left")
    for n in range(2):
        c.point((U * n, 1.2), r=1.8)
        c.point((U * n, 0.0), r=1.8)
        c.label((U * n, 0.0), str(n), pos="below", size="scriptsize")
    c.label((0.0, 1.2), "0", pos="above", size="scriptsize")
    c.label((U, 1.2), r"1 \otimes 1", pos="above", size="scriptsize", color="accent")
    c.arrow((0.0, 1.1), (0.0, 0.1), width=0.6)
    c.arrow((U, 1.1), (0.05, 0.1), width=0.8, color="accent")
    c.label((4.3, 0.6), r"\cdot 2 \text{ is zero}", pos="right", size="footnotesize", color="accent")
