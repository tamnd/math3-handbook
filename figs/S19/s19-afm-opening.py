"""S19, Chapter 9, fig:afm-opening (index.md).

The unit circle with the points of 30, 45 and 75 degrees; the height of the point of 75 degrees is sin 75 = 0.966,
less than sin 45 + sin 30 = 1.207.
"""
import math

from mhb.figlib import figure

d = math.radians
P30, P45, P75 = [(math.cos(d(t)), math.sin(d(t))) for t in (30, 45, 75)]
assert abs(P75[1] - (math.sqrt(6) + math.sqrt(2)) / 4) < 1e-12
assert P45[1] + P30[1] > 1.2 > 1 > P75[1]


@figure("s19-afm-opening", size=(3.6, 3.0), aspect="equal", alt="A quarter of the unit circle with rays from the origin to the points of 30, 45 and 75 degrees. A dashed vertical segment drops from the point of 75 degrees to the x-axis; a dotted horizontal segment joins it to the y-axis, where its height is marked sin 75 degrees, about 0.966.")
def opening(a):
    a.axes(-0.15, 1.25, -0.15, 1.2, xticks=[1], yticks=(), halo=True)
    a.arc((0, 0), 1, -5, 100, color="muted")
    for p, name in ((P30, "30^\\circ"), (P45, "45^\\circ")):
        a.segment((0, 0), p, color="muted")
        a.point(p, name, pos="right", color="muted", size="footnotesize")
    a.segment((0, 0), P75, color="accent")
    a.point(P75, "75^\\circ", pos="above right", color="accent", size="footnotesize")
    a.segment(P75, (P75[0], 0), color="accent", dash="dashed")
    a.segment(P75, (0, P75[1]), color="accent", dash="dotted")
    a.label((0, P75[1]), "\\sin 75^\\circ \\approx 0.966", pos="below left", color="accent", size="footnotesize")
