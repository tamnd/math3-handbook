"""T3, Chapter 12, fig:anrh-growth. Upper bounds for the growth exponent of zeta(sigma + it)."""

from fractions import Fraction as F

from _anrh import LONG, SHORT
from mhb.figlib import FULL, figure

HALF = F(1, 2)
CONVEX = [(-HALF, F(1)), (F(0), HALF), (F(1), F(0)), (F(3, 2), F(0))]
SIXTH = [(F(0), HALF), (HALF, F(1, 6)), (F(1), F(0))]
LINDELOF = [(-HALF, F(1)), (HALF, F(0)), (F(3, 2), F(0))]
BOURGAIN = F(13, 84)
assert (SIXTH[1][1] + SIXTH[2][1]) / 2 == F(1, 12)                      # the bound (1 - sigma)/3 at sigma = 3/4
assert BOURGAIN < F(1, 6) < F(1, 4)
ALT = ("Three broken lines over sigma from minus one half to 1.5. All follow the line one half minus sigma to the left of 0 and are 0 to the "
       "right of 1. Between them the densely dashed segment goes straight from one half to 0, the long dashed one has a corner at the "
       "height one sixth over sigma = one half, and the solid one goes down to 0 at sigma = one half and stays there. A dot lies a little "
       "below the corner.")


@figure("t3-anrh-growth", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def growth(c):
    f = [[(float(x), float(y)) for x, y in p] for p in (CONVEX, SIXTH, LINDELOF)]
    c.axes(-0.5, 1.5, 0, 1, xlabel=r"\sigma", ylabel="", xticks=[-0.5, 0.5, 1, 1.5], xticklabels=[r"-\frac12", r"\frac12", "1", r"\frac32"],
           yticks=[1 / 6, 0.25, 0.5, 1], yticklabels=[r"\frac16", r"\frac14", r"\frac12", "1"], origin=(0, 0), over=0.06, zero="0")
    c.curve(f[0][1:3], color="series2", dash=SHORT, width=1.1)
    c.curve(f[1], color="series3", dash=LONG, width=1.1)
    c.curve(f[2], color="series1", width=1.5)
    c.helper((0, 1 / 6), (0.5, 1 / 6))
    c.helper((0, 0.25), (0.5, 0.25))
    c.point((0.5, float(BOURGAIN)), color="ink", r=2.0)
    c.label((0.3, 0.35), r"\text{convexity}", pos="above right", size="footnotesize", color="series2")
    c.label((1.0, 0.0), r"\text{Lindel\"of}", pos="above right", size="footnotesize", color="series1", gap=5)
    c.label((-0.25, 0.75), r"\frac12 - \sigma", pos="above right", size="footnotesize", color="series1")
