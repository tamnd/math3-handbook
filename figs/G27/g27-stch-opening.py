"""G27, Chapter 3, fig:stch-opening. Three compactifications of the open interval (0, 1).

The program draws the circle S^1 with the one added point, the interval [0, 1] with its two added end points, and
the closure S of the curve e(t) = (t, sin(1/t)) for 0 < t < 1, with the added segment {0} x [-1, 1] and the added point
(1, sin 1). It samples the curve with u = 1/t on a uniform grid of step 0.05 from 1 to 60. It checks that the sampled
points have their second coordinate in [-1, 1], that the first coordinate decreases as u grows (so e is injective on the
samples), and that the curve comes within 0.01 of both ends of the added segment for u near 60.
"""

import math

from mhb.figlib import FULL, figure

X0, W = 6.2, 3.2  # the panel of S: t in (0, 1] goes to x = X0 + W t


def curve_point(u):
    t = 1.0 / u
    return (X0 + W * t, math.sin(u))


US = [1.0 + 0.05 * k for k in range(int((60.0 - 1.0) / 0.05) + 1)]
PTS = [curve_point(u) for u in US]
assert all(-1.0 <= y <= 1.0 for _, y in PTS)
assert all(p[0] > q[0] for p, q in zip(PTS, PTS[1:]))
NEAR = [p for p, u in zip(PTS, US) if u > 50.0]
assert max(y for _, y in NEAR) > 0.99 and min(y for _, y in NEAR) < -0.99
assert abs(PTS[0][1] - math.sin(1.0)) < 1e-12

ALT = ("Three pictures side by side. On the left, a circle with one marked point on its right side, the point that the "
       "circle adds to the open interval. In the middle, a horizontal segment with marked end points, the two points "
       "that the closed interval adds. On the right, the graph of sine of 1 over t, which oscillates faster and faster "
       "towards the left; a vertical segment at its left end and a marked point at its right end are the points added "
       "by its closure S.")


@figure("g27-stch-opening", size=(FULL * 0.95, 1.7), panels=1, alt=ALT)
def plot(c):
    c.circle((1.1, 0.0), 0.95, color="ink")
    c.point((2.05, 0.0), r=1.8, color="accent")
    c.label((1.1, -1.0), "S^1", pos="below", size="footnotesize")
    c.segment((3.0, 0.0), (5.2, 0.0), color="ink", width=1.0)
    c.point((3.0, 0.0), r=1.8, color="accent")
    c.point((5.2, 0.0), r=1.8, color="accent")
    c.label((3.0, 0.0), "0", pos="below", size="footnotesize")
    c.label((5.2, 0.0), "1", pos="below", size="footnotesize")
    c.label((4.1, -1.0), "[0, 1]", pos="below", size="footnotesize")
    c.curve(PTS, color="ink", width=0.5)
    c.segment((X0, -1.0), (X0, 1.0), color="accent", width=1.4)
    c.point(PTS[0], r=1.8, color="accent")
    c.label((X0 + W / 2, -1.0), "S", pos="below", size="footnotesize")
    c.view(-0.1, 9.6, -1.45, 1.15)
