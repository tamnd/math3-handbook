"""S24, Chapter 2, fig:nfo-transform (04-nfo-transformations.md).

Left: the logistic function L(x) = 1/(1 + e^(-x)) with its middle point (0, 1/2) and its ceiling y = 1. Right: the
model R(t) = 3000/(1 + e^(-0.5 (t - 10))) with the middle point (10, 1500) and the ceiling R = 3000.
"""
import math

from mhb.figlib import WIDE, figure

L = lambda x: 1 / (1 + math.exp(-x))
R = lambda t: 3000 * L(0.5 * (t - 10))
assert L(0) == 0.5 and R(10) == 1500 and abs(R(0) - 3000 / (1 + math.exp(5))) < 1e-9 and R(30) < 3000

ALT = ("Two S-shaped curves. Left: the logistic curve for x from minus 6 to 6 rises from near 0 to near the dashed "
       "ceiling y = 1, passing through its middle point (0, 1/2). Right: the curve R(t) for t from 0 to 25 weeks "
       "rises from about 20 to near the dashed ceiling 3000, passing through its middle point (10, 1500).")


@figure("s24-nfo-transform", size=(WIDE, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def transform(a, b):
    a.axes(-6, 6, 0, 1.2, xticks=[-4, -2, 2, 4], yticks=[0.5, 1], yticklabels=[r"\tfrac12", ""])
    a.label((0, 1), "1", pos="above left", size="footnotesize")   # off the dashed line
    a.segment((-6, 1), (6, 1), color="muted", dash="dashed")
    a.function(L, -6, 6)
    a.point((0, 0.5), r"(0, \tfrac12)", pos="right", color="accent", size="footnotesize")
    b.axes(0, 25, 0, 3500, xlabel="t", ylabel="R", xticks=[5, 10, 15, 20, 25], yticks=[1500, 3000])
    b.segment((0, 3000), (25, 3000), color="muted", dash="dashed")
    b.function(R, 0, 25)
    b.helper((10, 0), (10, 1500))
    b.point((10, 1500), "(10, 1500)", pos="right", color="accent", size="footnotesize")
