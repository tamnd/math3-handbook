"""S24, Chapter 6, fig:pmc-opening (index.md).

A wheel of radius 1 rolls to the right along the ground without slipping. A reflector on its rim starts at the bottom.
After the wheel has turned through the angle t, the centre is at (t, 1) and the reflector at (t - sin t, 1 - cos t).
The figure shows the wheel at t = 0, pi/2, pi, 3 pi/2 and 2 pi, the reflector on each, and the arch that it draws.
"""
import math

from mhb.figlib import WIDE, figure

TS = (0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi)


def P(t):
    return (t - math.sin(t), 1 - math.cos(t))


assert max(abs(a - b) for a, b in zip(P(math.pi), (math.pi, 2))) < 1e-12
assert max(abs(a - b) for a, b in zip(P(2 * math.pi), (2 * math.pi, 0))) < 1e-12

ALT = ("A horizontal ground line. Five circles of radius 1 stand on it, centred at x = 0, 1.57, 3.14, 4.71 and 6.28. "
       "On each circle a dot marks the reflector: at the bottom of the first, at the left of the second, at the top of "
       "the third, at the right of the fourth and at the bottom of the fifth. A thick arch through these dots rises "
       "from the ground at x = 0 to the height 2 at x = 3.14 and comes back to the ground at x = 6.28.")


@figure("s24-pmc-opening", size=(WIDE, 2.0), aspect="equal", alt=ALT)
def opening(c):
    c.segment((-1.3, 0), (7.6, 0), color="ink")
    for t in TS:
        c.circle((t, 1), 1, color="muted")
        c.segment((t, 1), P(t), color="muted")
        c.point((t, 1), color="muted", r=1.2)
    n = 160
    c.curve([P(2 * math.pi * i / n) for i in range(n + 1)], width=1.6)
    for t in TS:
        c.point(P(t), color="accent", r=2.2)
    c.label(P(math.pi), r"\text{top: } 2", pos="above", size="footnotesize")
    c.label((math.pi, 0), r"2\pi \approx 6.28 \text{ per arch}", pos="below", size="footnotesize")
