"""S18, Chapter 4, fig:expf-asymptote (02-expf-properties.md).

(a) y = 2^x for -8 <= x <= 1. (b) The heights for -10 <= x <= -5, drawn 100 units per 1 (ticks 0.01, 0.02, 0.03),
with the band 0 < y < 0.01 for x <= -7 shaded.
"""
from mhb.figlib import FULL, figure

assert 2 ** -7 < 0.01 < 2 ** -6
assert 2 ** -5 == 0.03125
S = 100.0  # panel (b) draws the height y at S * y


@figure("s18-expf-asymptote", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Two graphs of y = 2 to the x. Left: from x = -8 to x = 1 the curve falls towards the x-axis on the left and comes very close to it without touching. Right: a zoom of the part from x = -10 to x = -5 with heights up to 0.03. A shaded band of height 0.01 starts at x = -7 and goes to the left; the curve stays inside the band, above the axis.")
def asymptote(a, b):
    a.axes(-8.3, 1.3, 0, 2.2, xticks=[-8, -6, -4, -2, 1], yticks=[1, 2])
    a.function(lambda x: 2 ** x, -8.3, 1.1, n=301, color="accent")
    a.point((0, 1), color="ink")
    a.label((-5.5, 0.15), "y = 2^x", pos="above", color="accent")
    a.caption = r"$-8 \le x \le 1$"
    b.axes(-10.2, -4.8, 0, 3.4, origin=(-10.2, 0), xticks=[-10, -9, -8, -7, -6, -5], yticks=[1, 2, 3],
           yticklabels=["0.01", "0.02", "0.03"], zero="")
    b.region([(-10.2, 0), (-7, 0), (-7, 1), (-10.2, 1)], color="accent", k=0.85)
    b.segment((-7, 0), (-7, 1), color="muted", dash="dotted")
    b.function(lambda x: S * 2 ** x, -10.2, -4.8, n=301, color="accent")
    b.caption = r"heights near 0"
