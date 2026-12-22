"""T3, Chapter 2, fig:anzf-growth. Exponents a with zeta(sigma + it) = O(|t|^(a + epsilon)) against sigma.

For sigma <= 0 the exponent is 1/2 - sigma and for sigma >= 1 it is 0. The dashed segment is the convexity bound of
thm:anzf-convexity, and the dotted lines are the exponents under the Lindelof hypothesis. The program checks the order
of the values at sigma = 1/2: 0 < 13/84 < 1/6 < 1/4."""

from fractions import Fraction

from mhb.figlib import WIDE, figure

BEST = Fraction(13, 84)
assert 0 < BEST < Fraction(1, 6) < Fraction(1, 4)


def convexity(x):
    return 0.5 - x if x <= 0 else (1 - x) / 2 if x <= 1 else 0.0


assert convexity(0.5) == 0.25 and convexity(0) == 0.5 and convexity(1) == 0

ALT = ("A graph for sigma from -1/2 to 3/2. A solid line falls from height 1 to height 1/2 at sigma = 0, and another solid "
       "line runs along the axis from sigma = 1 on. A dashed segment joins the points (0, 1/2) and (1, 0). A dotted line "
       "falls from (0, 1/2) to (1/2, 0) and then follows the axis. A point at sigma = 1/2 has the height 13/84, between "
       "the dotted corner at 0 and the dashed segment at 1/4.")


@figure("t3-anzf-growth", size=(WIDE - 0.2, 2.2), aspect="auto", alt=ALT)
def growth(c):
    c.axes(-0.5, 1.5, 0, 1, xlabel=r"\sigma", ylabel="a", xticks=[-0.5, 0.5, 1],
           xticklabels=[r"-\frac{1}{2}", r"\frac{1}{2}", "1"], yticks=[0.25, 0.5, 1],
           yticklabels=["", "", "1"], over=0.08, zero="0")
    c.construction((0, 0.25), (0.5, 0.25))
    c.construction((0.5, 0), (0.5, 0.25))
    c.label((-0.02, 0.25), r"\frac{1}{4}", pos="left", size="footnotesize")
    c.label((-0.02, 0.45), r"\frac{1}{2}", pos="left", size="footnotesize")
    c.segment((-0.5, 1), (0, 0.5), color="series1", width=1.4)
    c.segment((1, 0), (1.5, 0), color="series1", width=1.4)
    c.segment((0, 0.5), (1, 0), color="series2", width=1.2, dash="dashed")
    c.path([(0, 0.5), (0.5, 0), (1, 0)], color="series3", width=1.3, dash="dotted")
    c.point((0.5, float(BEST)), color="ink", r=1.8)
    c.label((0.52, float(BEST) - 0.04), r"\frac{13}{84}", pos="right", size="footnotesize")
    c.label((0.72, 0.29), r"\frac{1 - \sigma}{2}", pos="center", size="small", color="series2")
    c.label((-0.17, 0.87), r"\frac{1}{2} - \sigma", pos="center", size="small", color="series1")
