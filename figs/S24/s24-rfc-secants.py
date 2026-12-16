"""S24, Chapter 12, fig:rfc-secants (03-rfc-slope-area.md).

The slope of y = 2^x at (0, 1). (a) Secant lines from (0, 1) to (h, 2^h) for h = 1, 0.5 and -1, with the slopes 1,
0.828 and 0.5, and the dashed line through (0, 1) with the slope ln 2 = 0.693. (b) The secant slope
s(h) = (2^h - 1)/h as a function of h, for h from -1 to 1. It is not defined at h = 0 (the hollow dot), but its
values on both sides come close to ln 2.
"""
import math

from mhb.figlib import FULL, figure

s = lambda h: (2 ** h - 1) / h
LN2 = math.log(2)
assert abs(s(1) - 1) < 1e-12 and abs(s(0.5) - 0.8284) < 1e-4 and abs(s(-1) - 0.5) < 1e-12
assert all(s(-h) < LN2 < s(h) for h in (1, 0.5, 0.1, 0.01, 0.001))

ALT = ("Two panels. Panel a: the curve y = 2 to the x for x from -1.2 to 1.3, the point (0, 1), and three secant "
       "lines from (0, 1): to (1, 2), to (0.5, 1.41) and to (-1, 0.5). A dashed line through (0, 1) lies between "
       "them. Panel b: the graph of the secant slope against h, for h from -1 to 1, a gently rising curve from 0.5 "
       "to 1, with a hollow dot at h = 0 at the height 0.693.")


@figure("s24-rfc-secants", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def secants(a, b):
    a.axes(-1.3, 1.4, 0, 2.6, xticks=[-1, 0.5, 1], yticks=[2], over=0.2, zero="")
    a.function(lambda x: 2 ** x, -1.3, 1.35)
    for h in (1, 0.5, -1):
        m = s(h)
        a.segment((-1.3, 1 - 1.3 * m), (1.4, 1 + 1.4 * m), color="ink", width=0.6)
        a.point((h, 2 ** h), color="ink", r=1.4)
    a.segment((-1.3, 1 - 1.3 * LN2), (1.4, 1 + 1.4 * LN2), color="muted", dash="dashed", width=0.8)
    a.point((0, 1), color="ink", r=1.5)
    a.caption = "secant lines through $(0, 1)$"
    b.axes(-1.1, 1.1, 0, 1.15, xlabel="h", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[0.5, 1], over=0.1,
           zero="")
    b.function(s, -1, -0.002)
    b.function(s, 0.002, 1)
    b.point((0, LN2), color="accent", hollow=True, r=1.8)
    b.segment((-1.1, LN2), (0, LN2), color="muted", dash="dashed", width=0.5)
    b.label((-1.1, LN2), "\\ln 2", pos="left", size="footnotesize")
    b.label((0.55, 1.0), "\\frac{2^h - 1}{h}", size="footnotesize")
    b.caption = "the secant slope against $h$"
