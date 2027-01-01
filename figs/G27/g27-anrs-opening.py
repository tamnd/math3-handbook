"""G27, Chapter 9, fig:anrs-opening. The disc, its boundary circle, and the radial retraction of the punctured disc.

Panel (a) shows the closed unit disc D^2 and its boundary circle S^1. Panel (b) shows the punctured disc and the
radial map x -> x / |x| along eight rays. The program checks that the radial map sends each drawn point to a point of
norm 1 on the same ray, and that it fixes the points of S^1.
"""

import math

from mhb.figlib import FULL, figure


def radial(p):
    n = math.hypot(p[0], p[1])
    return (p[0] / n, p[1] / n)


ANGLES = [math.radians(22.5 + 45 * k) for k in range(8)]
STARTS = [(0.3 * math.cos(t), 0.3 * math.sin(t)) for t in ANGLES]
ENDS = [radial(p) for p in STARTS]
for p, q, t in zip(STARTS, ENDS, ANGLES):
    assert abs(math.hypot(q[0], q[1]) - 1) < 1e-12
    assert abs(math.atan2(q[1], q[0]) - math.atan2(p[1], p[0])) < 1e-12
    s = (math.cos(t), math.sin(t))
    r = radial(s)
    assert abs(r[0] - s[0]) < 1e-12 and abs(r[1] - s[1]) < 1e-12

ALT = ("Two panels. (a) A shaded disc with a dark boundary circle, labelled D squared and S 1. (b) The same disc with "
       "a hollow dot at the centre, the point 0 that is removed. Eight arrows start near the centre and run along "
       "rays out to the boundary circle, the radial map that sends each point to the circle.")


@figure("g27-anrs-opening", size=(FULL * 0.8, 1.8), panels=2, alt=ALT)
def plot(a, b):
    a.region([(math.cos(t), math.sin(t)) for t in [2 * math.pi * k / 144 for k in range(144)]], color="accent")
    a.circle((0, 0), 1.0, color="ink", width=1.3)
    a.label((0.0, -0.1), "D^2", pos="center", size="footnotesize")
    a.label((0.71, 0.71), "S^1", pos="above right", size="footnotesize")
    a.view(-1.35, 1.35, -1.25, 1.25)
    b.region([(math.cos(t), math.sin(t)) for t in [2 * math.pi * k / 144 for k in range(144)]], color="accent")
    b.circle((0, 0), 1.0, color="ink", width=1.3)
    for p, q in zip(STARTS, ENDS):
        b.arrow(p, q, color="accent", width=0.9)
    b.point((0, 0), "0", pos="below", hollow=True, size="footnotesize")
    b.label((0.71, 0.71), "S^1", pos="above right", size="footnotesize")
    b.view(-1.35, 1.35, -1.25, 1.25)
