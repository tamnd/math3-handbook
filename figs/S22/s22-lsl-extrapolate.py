"""S22, Chapter 7, fig:lsl-extrapolate (05-lsl-predict.md).

The least-squares line of the drinks data, y = -67.2 + 7.25x, drawn solid over the measured temperatures 22 to 35
degrees and dashed outside them. At 0 degrees it gives -67 drinks.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import DRINKS, TEMPS, lsq, scatter

B, A = lsq(TEMPS, DRINKS)
assert abs(A + 67.16) < 0.01 and abs(A + 45 * B - 258.9) < 0.05
SY = 0.01


@figure("s22-lsl-extrapolate", size=(FULL * 0.6, 2.2), aspect="auto", alt="The drinks data with the least-squares line. The line is solid from 22 to 35 degrees, where the data are, and dashed from 0 to 22 and from 35 to 45 degrees. At 0 degrees the dashed line is below zero, at about -67 drinks.")
def extrapolate(c):
    c.axes(0, 46, SY * -90, SY * 280, xlabel="^\\circ C", ylabel="", xticks=[10, 20, 30, 40],
           yticks=[SY * v for v in (-50, 50, 100, 150, 200, 250)],
           yticklabels=["-50", "50", "100", "150", "200", "250"], origin=(0, 0), zero="0")
    c.segment((0, SY * A), (22, SY * (A + 22 * B)), color="accent", dash="dashed")
    c.segment((22, SY * (A + 22 * B)), (35, SY * (A + 35 * B)), color="accent")
    c.segment((35, SY * (A + 35 * B)), (45, SY * (A + 45 * B)), color="accent", dash="dashed")
    scatter(c, TEMPS, DRINKS, sy=SY, r=1.5)
    c.point((0, SY * A), color="accent", hollow=True, r=2.4)
    c.text((0, SY * 295), "drinks", pos="right", size="footnotesize")
