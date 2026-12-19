"""S24, Chapter 9, fig:sec-opening (index.md).

How steep is y = 2^x at (0, 1)? The secant from (0, 1) to (1, 2) has the slope 1 and the secant from (-1, 1/2) to
(0, 1) has the slope 1/2. The dashed tangent through (0, 1), of slope ln 2 = 0.693, lies between them.
"""
import math

from mhb.figlib import WIDE, figure

LN2 = math.log(2)
assert (2 ** 1 - 1) / 1 == 1 and (1 - 2 ** -1) / 1 == 0.5
assert 0.5 < LN2 < 1 and abs(LN2 - 0.693147) < 1e-6
assert abs((2 ** 0.1 - 1) / 0.1 - 0.7177) < 1e-4 and abs((1 - 2 ** -0.1) / 0.1 - 0.6697) < 1e-4

ALT = ("The rising curve y = 2 to the x for x from -1.6 to 1.6, through the point (0, 1). Two thin lines pass through "
       "(0, 1): one to the point (1, 2) of the curve, with slope 1, and one to the point (-1, 0.5), with slope 0.5. A "
       "dashed line of slope 0.693 between them touches the curve at (0, 1).")


@figure("s24-sec-opening", size=(WIDE, 2.5), aspect="equal", alt=ALT)
def opening(c):
    c.axes(-1.8, 1.8, 0, 3.1, xticks=[-1, 1], yticks=[1, 2, 3], yticklabels=["", "2", "3"])
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)   # the lines meet at (0, 1) from below
    c.function(lambda x: 2 ** x, -1.8, 1.65)
    c.segment((-1.0, 0.0), (1.6, 2.6), color="muted", width=0.8)
    c.segment((-1.8, 0.1), (1.8, 1.9), color="muted", width=0.8)
    c.segment((-1.443, 0.0), (1.8, 1 + 1.8 * LN2), color="ink", dash="dashed", width=0.9)
    c.point((0, 1), color="ink")
    c.point((1, 2), color="muted")
    c.point((-1, 0.5), color="muted")
    c.text((1.6, 2.6), "slope 1", pos="right", size="footnotesize", color="muted")
    c.text((1.8, 1.9), "slope 0.5", pos="right", size="footnotesize", color="muted")
    c.text((1.8, 1 + 1.8 * LN2), "slope 0.693", pos="right", size="footnotesize")
    c.label((1.55, 2 ** 1.55), "y = 2^x", pos="right", color="accent")
