"""T3, Chapter 1, fig:ands-sector. The angle of uniform convergence and the ratio |w|/delta = 1/cos(arg w)."""

import math

from mhb.figlib import FULL, figure

ALPHA, ARG, R = 55, 35, 2.3
W = (R * math.cos(math.radians(ARG)), R * math.sin(math.radians(ARG)))
assert abs(math.hypot(*W) / W[0] - 1 / math.cos(math.radians(ARG))) < 1e-12
XS, YS = 1.7 / 90, 0.62
ALT = ("(a) A point s_0 and a shaded angle that opens to the right, symmetric to the horizontal line through s_0. From s_0 "
       "a segment of the length |w| goes to a point s in the angle. Its horizontal part has the length delta. A dashed "
       "vertical line goes through s_0. (b) The graph of 1 over the cosine, for angles from -90 to 90 degrees. It is 1 at "
       "0 and 2 at 60 degrees, and it grows without bound near 90 degrees.")


@figure("t3-ands-sector", size=(FULL * 0.9, 2.1), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def sector(c, d):
    a = [math.radians(-ALPHA + 2 * ALPHA * i / 60) for i in range(61)]
    c.region([(0, 0)] + [(2.6 * math.cos(t), 2.6 * math.sin(t)) for t in a], k=0.8)
    for q in (-ALPHA, ALPHA):
        c.segment((0, 0), (2.6 * math.cos(math.radians(q)), 2.6 * math.sin(math.radians(q))), color="muted", width=0.6)
    c.segment((0, -2.1), (0, 2.1), color="muted", dash="dashed", width=0.6)
    c.segment((0, 0), W, color="accent", width=1.1)
    c.segment((0, 0), (W[0], 0), color="ink", width=0.8)
    c.segment((W[0], 0), W, color="muted", width=0.5)
    c.angle((0, 0), (W[0], 0), W, r=18)
    c.point((0, 0), "s_0", pos="left")
    c.point(W, "s", pos="right")
    c.label((W[0] * 0.64, W[1] * 0.64), r"\lvert w \rvert", pos="below right", size="footnotesize")
    c.label((W[0] * 0.6, 0), r"\delta", pos="below", size="footnotesize")
    d.axes(-90 * XS, 90 * XS, 0, 5 * YS, xlabel="", ylabel=r"1/\cos \arg w", over=0.12, zero="",
           xticks=[k * XS for k in (-90, -60, 0, 60, 90)],
           xticklabels=[r"-90^\circ", r"-60^\circ", "0", r"60^\circ", r"90^\circ"],
           yticks=[k * YS for k in (1, 2, 3, 4)], yticklabels=["", "2", "3", "4"])
    d.label((0, YS), "1", pos="below right", size="footnotesize", gap=3)
    top = math.degrees(math.acos(1 / 5))
    d.curve([(x * XS, YS / math.cos(math.radians(x))) for x in [-top + 2 * top * i / 200 for i in range(201)]])
    for k in (-90, 90):
        d.segment((k * XS, 0), (k * XS, 5 * YS), color="muted", dash="dashed", width=0.5)
