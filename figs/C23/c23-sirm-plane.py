"""C23, Chapter 4, fig:sirm-plane. Orbits of the SIR model eq:sirm-sir with R0 = 2.5 in the triangle s, i >= 0,
s + i <= 1. Each orbit is a level set of the first integral of thm:sirm-final-size, part 2:
i = s0 + i0 - s + ln(s/s0)/R0, from s0 down to the root s_inf of eq:sirm-final-relation.

The program checks that each orbit with R0 s0 > 1 has its top at s = 1/R0 with the value eq:sirm-peak, and that
each orbit ends at a point s_inf < 1/R0.
"""

import math

from mhb.figlib import figure

R0 = 2.5
STARTS = (0.995, 0.9, 0.75, 0.6, 0.45, 0.3)


def s_inf(s0, i0):
    x = 0.0
    for _ in range(100000):
        nx = s0 * math.exp(-R0 * (s0 + i0 - x))
        if nx - x < 1e-15:
            return nx
        x = nx
    return x


ORBITS = []
for s0 in STARTS:
    i0 = 1 - s0
    se = s_inf(s0, i0)
    assert R0 * se < 1 and abs(math.log(s0 / se) - R0 * (s0 + i0 - se)) < 1e-12
    pts = []
    for k in range(401):
        s = se + (s0 - se) * k / 400
        pts.append((s, max(0.0, s0 + i0 - s + math.log(s / s0) / R0)))
    top = max(pts, key=lambda p: p[1])
    if R0 * s0 > 1:
        peak = s0 + i0 - (1 + math.log(R0 * s0)) / R0
        assert abs(top[0] - 1 / R0) < (s0 - se) / 400 + 1e-12 and abs(top[1] - peak) < 1e-4
    else:
        assert top[0] == s0
    ORBITS.append(pts)

ALT = ("The triangle with s from 0 to 1 across and i from 0 to 1 up, bounded by the line s + i = 1. Six orbits "
       "start on that line and run to the left. Those that start right of the dashed vertical line s = 0.4 rise, "
       "reach their top on the dashed line and fall to the s axis left of it. The orbits that start left of the "
       "dashed line fall at once.")


@figure("c23-sirm-plane", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def plane(c):
    c.axes(0, 1.05, 0, 1.05, xlabel="s", ylabel="i", xticks=[0.4, 1], yticks=[0.5, 1], over=0.05)
    c.segment((0, 1), (1, 0), color="muted")
    c.segment((1 / R0, 0), (1 / R0, 1), color="muted", dash="dashed")
    c.label((1 / R0, 1), "s = 1/R_0", pos="right", size="footnotesize", color="muted")
    for pts in ORBITS:
        c.curve(pts, color="series1")
