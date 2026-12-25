"""G8, Chapter 1, fig:rmet-ellipses.

The unit balls of a metric, scaled by rho = 0.2, in a chart. Left: the round sphere in the chart of the longitude u and
the latitude v, with the metric cos(v)^2 du^2 + dv^2. The ball {w : |w| <= rho} at a point is the ellipse with the half
axes rho/cos v and rho, drawn at the latitudes 0, +-30 and +-60 degrees, where the half axis in u is 0.2000, 0.2309
and 0.4000. Right: the half-plane with (dx^2 + dy^2)/y^2, where the ball is the disc of radius rho y, drawn at y = 1/2,
1 and 2.

The program checks that each drawn boundary point w has the length rho in the metric at the centre.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RHO = 0.2
TS = np.linspace(0, 2 * math.pi, 61)


def ball(centre, metric):
    """The boundary of the ball of radius RHO for the diagonal metric (E, G) at the centre."""
    E, G = metric
    pts = [np.array([RHO / math.sqrt(E) * math.cos(t), RHO / math.sqrt(G) * math.sin(t)]) for t in TS]
    for w in pts:
        assert abs(math.sqrt(E * w[0] ** 2 + G * w[1] ** 2) - RHO) < 1e-12
    return [np.asarray(centre) + w for w in pts]


LATS = [math.radians(d) for d in (-60, -30, 0, 30, 60)]
assert [round(RHO / math.cos(v), 4) for v in LATS] == [0.4, 0.2309, 0.2, 0.2309, 0.4]
ALT = ("Two panels. On the left, a rectangle with a grid of ellipses that are circles on the middle row and get wider "
       "towards the top and the bottom. On the right, a half-plane with three rows of discs whose size grows in "
       "proportion to the height.")


@figure("g8-rmet-ellipses", size=(FULL, 2.0), panels=2, ratios=(1.45, 1), share=False, alt=ALT)
def ellipses(a, b):
    a.path([(-math.pi, -math.pi / 2), (math.pi, -math.pi / 2), (math.pi, math.pi / 2), (-math.pi, math.pi / 2)],
           color="muted", width=0.5, closed=True)
    for u in np.linspace(-2.5, 2.5, 6):
        for v in LATS:
            a.region(ball((u, v), (math.cos(v) ** 2, 1.0)), color="series1", k=0.75, edge="series1", width=0.7)
            a.point((u, v), r=0.6)
    a.label((math.pi, -math.pi / 2), "u", pos="below left", size="footnotesize")
    a.label((-math.pi, math.pi / 2), "v", pos="below left", size="footnotesize")
    b.path([(-1.9, 0), (1.9, 0)], color="muted", width=0.6)
    for y, n in ((0.5, 7), (1.0, 5), (2.0, 3)):
        for x in np.linspace(-1.35, 1.35, n):
            b.region(ball((x, y), (1 / y ** 2, 1 / y ** 2)), color="series2", k=0.75, edge="series2", width=0.7)
            b.point((x, y), r=0.6)
        b.label((-1.9, y), {0.5: r"\frac{1}{2}", 1.0: "1", 2.0: "2"}[y], pos="left", size="footnotesize")
    b.label((1.9, 0), "x", pos="below", size="footnotesize")
    b.label((-1.9, 2.45), "y", pos="left", size="footnotesize")
