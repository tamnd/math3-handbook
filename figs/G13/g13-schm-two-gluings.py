"""G13, Chapter 3, fig:schm-two-gluings. Two lines glued outside their origins, by u = t and by u = 1/t.

The program joins the point t of the first line to the point u of the second line, for both rules, and checks that each
rule is its own inverse.
"""

import math

from mhb.figlib import FULL, figure

T = (-3.0, -1.5, -0.75, 0.75, 1.5, 3.0)
S = 1.5                                  # the unit 1 of the coordinates is drawn as S, so 1/t sends x to S * S / x
RULES = [lambda x: x, lambda x: S * S / x]
for rule in RULES:
    assert all(abs(rule(rule(x)) - x) < 1e-12 and any(abs(rule(x) - y) < 1e-12 for y in T) for x in T)

L, Y1, Y2 = 3.5, 2.2, 0.8
ALT = ("In both pictures there are two lines, one above the other, with hollow dots at the origins, and thin segments that join "
       "the points that are glued. Left, for u = t, the segments are vertical, and the glued space below is a line with two "
       "dots, one above the other, at the origin. Right, for u = 1/t, the segments cross on each side of the origin, and the glued "
       "space below is a circle with the origin t = 0 at the bottom and the origin u = 0 at the top.")


@figure("g13-schm-two-gluings", size=(FULL, 2.9), panels=2, alt=ALT)
def two(a, b):
    for c, rule, name in ((a, RULES[0], "u = t"), (b, RULES[1], "u = 1/t")):
        c.label((0, Y1 + 0.45), name, pos="above", gap=2)
        for y, v in ((Y1, "t"), (Y2, "u")):
            c.curve([(-L, y), (L, y)], width=1.1)
            c.point((0, y), color="ink", hollow=True, r=2.8)
            c.label((L, y), v, pos="right", size="small", gap=4)
        for x in T:
            c.segment((x, Y1), (rule(x), Y2), color="muted", width=0.7)
            c.point((x, Y1), color="accent", r=1.6)
            c.point((rule(x), Y2), color="accent", r=1.6)
        c.arrow((0, 0.35), (0, -0.35), color="ink", width=0.8)
    y = -1.75
    a.curve([(-L, y), (L, y)], width=1.1)
    a.curve([(-0.25, y), (0.25, y)], color="white", width=4)
    a.point((0, y + 0.2), color="ink", hollow=True, r=2.8)
    a.point((0, y - 0.2), color="ink", hollow=True, r=2.8)
    a.label((0, y + 0.2), "t = 0", pos="above", size="footnotesize", gap=5)
    a.label((0, y - 0.2), "u = 0", pos="below", size="footnotesize", gap=5)
    for x in T:
        a.point((x, y), color="accent", r=1.6)
    b.circle((0, y), 1.0, color="accent", width=1.1)
    b.point((0, y - 1), color="ink", hollow=True, r=2.8)
    b.point((0, y + 1), color="ink", hollow=True, r=2.8)
    b.label((0.3, y - 1.13), "t = 0", pos="right", size="footnotesize", gap=8)
    b.label((0.3, y + 1.13), "u = 0", pos="right", size="footnotesize", gap=8)
    for x in T:                          # the point t of the circle, by the angle 2 arctan t from the bottom
        s = 2 * math.atan(x / S)
        b.point((math.sin(s), y - math.cos(s)), color="accent", r=1.6)
