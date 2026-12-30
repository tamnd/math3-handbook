"""D15, Chapter 7, fig:dimr-ann. The approximate near neighbour problem in the plane, with r = 1 and c = 2.
The query q is the origin. One point p lies within r of q, three points lie between r and cr, and eight points lie
farther than cr. The program checks these distances.
"""

import math

from mhb.figlib import figure, style

R, C = 1.0, 2.0
P = (0.55, 0.45)
MID = [(-1.3, 0.6), (0.4, -1.5), (1.6, 0.9)]
FAR = [(2.6, 1.2), (-2.4, -1.3), (-2.0, 1.9), (2.3, -1.6), (0.3, 2.6), (-0.6, -2.5), (2.8, -0.2), (-2.9, 0.3)]

assert math.hypot(*P) <= R
assert all(R < math.hypot(*x) <= C * R - 0.1 for x in MID)
assert all(math.hypot(*x) > C * R + 0.4 for x in FAR)

ALT = ("A query point q at the centre of two circles: a solid circle of radius r and a dashed circle of radius cr, "
       "with c = 2. One point p lies inside the small circle. Three points lie between the two circles, and eight "
       "hollow points lie outside the dashed circle.")


@figure("d15-dimr-ann", size=(3.4, 3.0), aspect="equal", alt=ALT)
def draw(c):
    c.circle((0, 0), R, color="ink", width=style.CTRL)
    c.circle((0, 0), C * R, color="ink", width=style.CTRL, dash="dashed")
    a = math.radians(205)
    c.segment((0, 0), (R * math.cos(a), R * math.sin(a)), color="muted", width=style.CTRL)
    c.label((0.5 * R * math.cos(a), 0.5 * R * math.sin(a)), "r", pos="above", size="footnotesize")
    b = math.radians(-60)
    c.segment((0, 0), (C * R * math.cos(b), C * R * math.sin(b)), color="muted", width=style.CTRL)
    c.label((0.75 * C * R * math.cos(b), 0.75 * C * R * math.sin(b)), "cr", pos="right", size="footnotesize")
    c.point((0, 0), "q", pos="below left")
    c.point(P, "p", pos="below right", color="series1")
    for x in MID:
        c.point(x, color="series2")
    for x in FAR:
        c.point(x, color="ink", hollow=True)
