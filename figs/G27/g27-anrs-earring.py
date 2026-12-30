"""G27, Chapter 9, fig:anrs-earring. The Hawaiian earring and the retraction r_2.

The circles C_n have centre (1/n, 0) and radius 1/n for n = 1, ..., 12; the circle C_2 is dark. The program checks that
each circle passes through the point 0, that C_n lies in the closed disc of radius 2/n round 0 (so a disc of radius e
round 0 holds every C_n with n >= 2/e), and that two different circles meet only at 0.
"""

import math

from mhb.figlib import FULL, figure

N = 12
CIRCLES = [((1 / n, 0.0), 1 / n) for n in range(1, N + 1)]
for n, ((cx, cy), r) in enumerate(CIRCLES, start=1):
    assert abs(math.hypot(cx, cy) - r) < 1e-15
    for k in range(360):
        t = math.radians(k)
        p = (cx + r * math.cos(t), cy + r * math.sin(t))
        assert math.hypot(*p) <= 2 / n + 1e-12
for m in range(1, N + 1):
    for n in range(m + 1, N + 1):
        (cx, _), r = CIRCLES[n - 1]
        for k in [k for k in range(1, 360) if k != 180]:
            t = math.radians(k)
            p = (cx + r * math.cos(t), r * math.sin(t))
            assert abs(math.hypot(p[0] - 1 / m, p[1]) - 1 / m) > 1e-9

ALT = ("Twelve circles in the plane. All of them touch at one point on the left, labelled 0, and their centres lie on "
       "a horizontal line to its right. The radii are 1, 1/2, 1/3 and so on, so the circles shrink towards 0. The "
       "second circle, C 2, is dark; the others are grey. The largest two are labelled C 1 and C 2.")


@figure("g27-anrs-earring", size=(FULL * 0.8, 2.0), panels=1, alt=ALT)
def plot(c):
    for n, (ctr, r) in enumerate(CIRCLES, start=1):
        if n == 2:
            continue
        c.circle(ctr, r, color="muted", width=0.7)
    c.circle(CIRCLES[1][0], CIRCLES[1][1], color="accent", width=1.6)
    c.label((1.0 + 1.0 / math.sqrt(2), 1 / math.sqrt(2)), "C_1", pos="above right", size="footnotesize")
    c.label((0.5 + 0.5 / math.sqrt(2), 0.5 / math.sqrt(2)), "C_2", pos="above right", size="footnotesize",
            color="accent")
    c.point((0, 0), "0", pos="left", size="footnotesize")
    c.view(-0.25, 2.15, -1.08, 1.08)
