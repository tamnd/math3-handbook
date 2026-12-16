"""S22, Chapter 11, fig:mis-prior.

The fraction of significant results that come from true null hypotheses, (1 - f) a / ((1 - f) a + f w), against the
fraction f of tested hypotheses that are false, for the level a = 0.05 and the power w = 0.8 (filled curve) or
w = 0.2 (lighter curve). The point marks f = 0.1, w = 0.8, where the fraction is 45/125 = 0.36.
"""
from fractions import Fraction as F

from mhb.figlib import WIDE, figure

A = F(1, 20)


def wrong(f, w):
    """The fraction of significant results that come from true null hypotheses."""
    return (1 - f) * A / ((1 - f) * A + f * w)


assert wrong(F(1, 10), F(4, 5)) == F(36, 100)
assert round(float(wrong(F(1, 10), F(1, 5))), 2) == 0.69 and round(float(wrong(F(1, 2), F(4, 5))), 3) == 0.059
assert round(float(wrong(F(1, 100), F(4, 5))), 2) == 0.86


@figure("s22-mis-prior", size=(WIDE, 2.5), aspect="auto", alt="Two falling curves of the fraction of significant results that come from true null hypotheses, against the fraction of tested hypotheses that are false, from 0.01 to 0.5. For the power 0.8 the curve falls from 0.86 to 0.06 and passes through 0.36 at 0.1. For the power 0.2 the curve lies higher, at 0.69 for 0.1.")
def prior(c):
    c.axes(0, 54, 0, 100, xlabel="f", ylabel="", xticks=[10, 20, 30, 40, 50],
           xticklabels=["0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[25, 50, 75, 100],
           yticklabels=["0.25", "0.5", "0.75", "1"], zero="")
    c.function(lambda x: 100 * float(wrong(F(x) / 100, F(1, 5))), 1, 50, color="muted", n=120)
    c.function(lambda x: 100 * float(wrong(F(x) / 100, F(4, 5))), 1, 50, color="accent", n=120)
    c.point((10, 36), color="accent")
    c.helper((10, 0), (10, 36))
    c.text((10, 36), "0.36", pos="right", size="footnotesize")
    c.text((30, 100 * float(wrong(F(3, 10), F(1, 5)))), "power 0.2", pos="above right", size="footnotesize")
    c.text((30, 100 * float(wrong(F(3, 10), F(4, 5)))), "power 0.8", pos="above right", size="footnotesize")
