"""N3, Chapter 11, fig:bder-mean-value.

The curve f(t) = (cos t, sin t). (a) On [0, 2 pi] the chord f(2 pi) - f(0) is 0, while each velocity f'(t) has length
1, so f(2 pi) - f(0) = 2 pi f'(t) holds for no t. (b) On [0, pi/2] the chord f(pi/2) - f(0) = (-1, 1) has length
sqrt 2 = 1.414. The vector (pi/2) f'(pi/4), drawn outside the arc, has the same direction and the length pi/2 = 1.571, and the vectors
(pi/2) f'(t) for other t point in other directions, so again no t gives equality. The mean value inequality
|f(b) - f(a)| <= (b - a) sup |f'| still holds: 1.414 <= 1.571.

The method: the program checks that |(pi/2) f'(t) - (-1, 1)| >= pi/2 - sqrt 2 on samples of [0, pi/2].
"""

import math

from mhb.figlib import FULL, figure

T = [2 * math.pi * i / 240 for i in range(241)]
Q = [math.pi / 2 * i / 120 for i in range(121)]
for t in Q:
    d = (-math.pi / 2 * math.sin(t) + 1, math.pi / 2 * math.cos(t) - 1)
    assert math.hypot(*d) >= math.pi / 2 - math.sqrt(2) - 1e-12
ALT = ("Two panels. Left: the unit circle with four short velocity arrows tangent to it, and one marked point where "
       "the curve starts and ends. Right: a quarter circle from (1, 0) to (0, 1), the chord between its ends as a "
       "dark arrow, and a longer parallel arrow, the velocity at the middle of the arc times pi over 2.")


@figure("n3-bder-mean-value", size=(FULL * 0.85, 2.1), panels=2, share=False, alt=ALT)
def mean_value(a, b):
    a.view(-1.6, 1.6, -1.45, 1.45)
    a.curve([(math.cos(t), math.sin(t)) for t in T], color="ink", width=1.0)
    for k in range(4):
        t = k * math.pi / 2 + math.pi / 4
        p = (math.cos(t), math.sin(t))
        a.vector(p, (-0.55 * math.sin(t), 0.55 * math.cos(t)), color="accent", width=0.6)
    a.point((1, 0), r"f(0) = f(2\pi)", pos="right", size="scriptsize")
    a.caption = r"$t \in [0, 2\pi]$"
    b.view(-0.55, 1.95, -0.2, 1.75)
    b.curve([(math.cos(t), math.sin(t)) for t in Q], color="ink", width=1.0)
    b.arrow((1, 0), (0, 1), color="ink", width=0.8)
    m = (math.cos(math.pi / 4), math.sin(math.pi / 4))
    v = (-math.pi / 2 * math.sin(math.pi / 4), math.pi / 2 * math.cos(math.pi / 4))
    c = (0.95, 0.95)
    b.arrow((c[0] - v[0] / 2, c[1] - v[1] / 2), (c[0] + v[0] / 2, c[1] + v[1] / 2), color="accent", width=0.8)
    b.point(m, color="accent", r=1.2)
    b.point((1, 0), r"f(0)", pos="below", size="scriptsize")
    b.point((0, 1), r"f(\pi/2)", pos="left", size="scriptsize")
    b.label((0.5, 0.5), r"\sqrt2", pos="below left", size="scriptsize")
    b.label((c[0] + 0.3, c[1] + 0.3), r"\tfrac{\pi}{2} f'(\tfrac{\pi}{4})", pos="right", size="scriptsize",
            color="accent")
    b.caption = r"$t \in [0, \pi/2]$"
