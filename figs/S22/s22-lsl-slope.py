"""S22, Chapter 7, fig:lsl-slope (02-lsl-line.md).

(a) The five pupils of S22 Chapter 6 with three lines through the point of the means (3, 60), of slopes 2, 4.5 and
7. (b) For the line through (3, 60) with the slope b, the sum of the squared residuals is 10(b - 4.5)^2 + 47.5.
"""
from mhb.figlib import FULL, figure

from s22_lsl_draw import HOURS, SCORES, rss

for bb in (0, 2, 4.5, 7, 9):
    assert abs(rss(HOURS, SCORES, 60 - 3 * bb, bb) - (10 * (bb - 4.5) ** 2 + 47.5)) < 1e-9
SY = 0.12
SQ = 0.008


@figure("s22-lsl-slope", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="(a) Five points with three lines through the point (3, 60): a flat one of slope 2, a middle one of slope 4.5 that follows the points, and a steep one of slope 7. (b) A parabola of the sum of squares against the slope, lowest at b = 4.5 with the value 47.5.")
def slope(a, b):
    a.axes(0, 6, 0, SY * 50, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5],
           yticks=[SY * (v - 35) for v in (40, 60, 80)], yticklabels=["40", "60", "80"], origin=(0, 0), zero="")
    for bb, col, dash in ((2, "muted", "dashed"), (4.5, "accent", "solid"), (7, "muted", "dotted")):
        a.segment((0.5, SY * (60 + bb * (0.5 - 3) - 35)), (5.5, SY * (60 + bb * (5.5 - 3) - 35)), color=col,
                  dash=dash)
    for x, y in zip(HOURS, SCORES):
        a.point((x, SY * (y - 35)))
    a.point((3, SY * 25), color="accent", hollow=True, r=2.6)
    a.label((5.5, SY * (60 + 7 * 2.5 - 35)), "b = 7", pos="left", size="footnotesize")
    a.label((5.5, SY * (60 + 2 * 2.5 - 35)), "b = 2", pos="below", size="footnotesize")
    a.caption = "lines through $(3, 60)$"
    b.axes(0, 9, 0, SQ * 260, xlabel="b", ylabel="", xticks=[0, 2, 4.5, 7, 9], xticklabels=["0", "2", "4.5", "7", "9"],
           yticks=[SQ * v for v in (47.5, 100, 200)], yticklabels=["47.5", "100", "200"], origin=(0, 0), zero="")
    b.function(lambda bb: SQ * (10 * (bb - 4.5) ** 2 + 47.5), 0, 9, color="accent")
    b.helper((4.5, 0), (4.5, SQ * 47.5))
    b.point((4.5, SQ * 47.5))
    b.caption = "the sum of squares against the slope"
