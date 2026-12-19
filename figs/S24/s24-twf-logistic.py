"""S24, Chapter 1, fig:twf-logistic (02-twf-exp-log.md, prop:twf-logistic).

The logistic function L(x) = 1/(1 + e^(-x)) for -6 <= x <= 6, between its two dashed asymptotes y = 0 and y = 1.
It passes through (0, 1/2), the centre of its half-turn symmetry L(-x) = 1 - L(x). The thin curve is y = e^x,
which hugs L on the left (L(x) is close to e^x when x is very negative) and leaves it near x = -1.
"""
import math

from mhb.figlib import FULL, figure

L = lambda x: 1 / (1 + math.exp(-x))
assert L(0) == 0.5 and all(math.isclose(L(-x), 1 - L(x)) for x in (0.3, 1.7, 4.2))
assert 0 < L(-30) < L(30) < 1 and abs(L(-5) - math.exp(-5)) < 5e-5

ALT = ("An S-shaped curve rising from just above the x-axis on the left to just below the dashed line y = 1 on the "
       "right, crossing the y-axis at one half, where a dot marks its centre. A thinner curve, y = e to the x, "
       "follows the S-curve closely on the left and then climbs away above it near x = -1.")


@figure("s24-twf-logistic", size=(FULL * 0.85, 2.1), aspect="auto", alt=ALT)
def logistic(c):
    c.view(-6.5, 7.2, -0.35, 1.55)
    c.axes(-6, 6.3, 0, 1.25, xticks=[-6, -4, -2, 2, 4, 6], yticks=[0.5, 1], yticklabels=["", ""])
    # The dashed line y = 1 runs through the place of its label, and both curves pass left of 1/2.
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    c.label((0, 0.5), r"\tfrac{1}{2}", pos="below right", size="footnotesize", gap=3)
    c.segment((-6, 1), (6.3, 1), color="muted", dash="dashed", width=0.5)
    c.function(math.exp, -6, math.log(1.25), color="muted", width=0.7)
    c.function(L, -6, 6.3, color="accent")
    c.point((0, 0.5), color="accent")
    c.label((6.3, L(6.3)), "y = L(x)", pos="below left", size="footnotesize", color="accent")
    c.label((math.log(1.25), 1.25), "y = e^x", pos="right", size="footnotesize", color="muted")
