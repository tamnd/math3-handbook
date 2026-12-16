"""S22, Chapter 7, fig:lsl-constant (01-lsl-residuals.md).

(a) The five scores 50, 55, 65, 60, 70 of S22 Chapter 6 with the horizontal line y = 60, their mean, and the
residuals. (b) The sum of the squared residuals of the line y = c is 250 + 5(c - 60)^2, least at c = 60.
"""
from mhb.figlib import FULL, figure

from s22_lsl_draw import HOURS, SCORES, rss

assert rss(HOURS, SCORES, 60, 0) == 250
for cc in (50, 55, 62.5, 70):
    assert abs(rss(HOURS, SCORES, cc, 0) - (250 + 5 * (cc - 60) ** 2)) < 1e-9
SY = 0.25
SQ = 0.01


@figure("s22-lsl-constant", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="(a) Five points at heights 50, 55, 65, 60 and 70 above x = 1 to 5, with a horizontal line at 60 and vertical segments from each point to the line. (b) A parabola that opens upwards with its lowest point at c = 60, where the sum of squares is 250.")
def constant(a, b):
    a.axes(0, 6, 0, SY * 30, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5],
           yticks=[SY * (v - 45) for v in (50, 60, 70)], yticklabels=["50", "60", "70"], origin=(0, 0), zero="")
    a.segment((0.5, SY * 15), (5.5, SY * 15), color="accent")
    for x, y in zip(HOURS, SCORES):
        a.segment((x, SY * (y - 45)), (x, SY * 15), color="muted", width=0.6)
        a.point((x, SY * (y - 45)))
    a.label((5.5, SY * 15), "y = 60", pos="right", size="footnotesize")
    a.caption = "the line $y = 60$"
    b.axes(48, 72, 0, SQ * 1000, xlabel="c", ylabel="", xticks=[50, 55, 60, 65, 70],
           yticks=[SQ * v for v in (250, 500, 750, 1000)], yticklabels=["250", "500", "750", "1000"], origin=(48, 0),
           zero="")
    b.function(lambda cc: SQ * (250 + 5 * (cc - 60) ** 2), 48, 72, color="accent")
    b.helper((60, 0), (60, SQ * 250))
    b.point((60, SQ * 250))
    b.caption = "the sum of squares for $y = c$"
