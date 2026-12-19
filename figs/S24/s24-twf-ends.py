"""S24, Chapter 1, fig:twf-ends (05-twf-features.md).

Four ways for a graph to end on the right, for 0 <= x <= 8: (a) ln x grows without bound, slowly; (b) the logistic
function comes close to the dashed line y = 1; (c) 1/x comes close to the x-axis; (d) sin x keeps oscillating and
comes close to no line.
"""
import math

from mhb.figlib import FULL, figure

L = lambda x: 1 / (1 + math.exp(-x))
assert math.log(8) < 2.1 and 1 - L(8) < 1e-3 and 1 / 8 == 0.125 and math.exp(10) > 22000

ALT = ("Four small graphs side by side, each for x from 0 to 8. First: the curve y = ln x rising slowly without "
       "levelling off. Second: the logistic curve levelling off just below a dashed line y = 1. Third: the curve "
       "y = 1/x falling towards the x-axis. Fourth: the sine wave going up and down between -1 and 1.")


@figure("s24-twf-ends", size=(FULL, 1.5), panels=4, aspect="auto", alt=ALT)
def ends(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-0.6, 9.0, -1.6, 2.6)
    for p in (a, b, c):
        p.axes(0, 8.2, -1.3, 2.2, xticks=[2, 4, 6], yticks=[1], zero="")
    a.function(math.log, math.exp(-1.3), 8.2, color="accent")
    a.caption = "grows without bound"
    b.segment((0, 1), (8.2, 1), color="muted", dash="dashed", width=0.5)
    b.function(L, 0, 8.2, color="accent")
    b.caption = r"comes close to $y = 1$"
    c.function(lambda x: 1 / x, 0.46, 8.2, color="accent")
    c.caption = r"comes close to $y = 0$"
    d.axes(0, 8.2, -1.3, 2.2, xticks=[2, 4, 6], xticklabels=["2", "", ""], yticks=[1], zero="")
    for x in (4, 6):   # the sine wave is below the axis here, so the numbers go above it
        d.label((x, 0), str(x), pos="above", size="footnotesize", gap=2.6)
    d.function(math.sin, 0, 8.2, color="accent")
    d.caption = "oscillates"
