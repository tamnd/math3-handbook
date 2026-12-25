"""T8, Chapter 9, fig:dsub-region. The region |xy(x + y)| < 6 and its integer points.

The region is star-shaped from 0: on the ray at the angle t it is r^3 |g(t)| < 6 with g(t) = cos t sin t (cos t + sin t).
The program draws it as one polygon, cut to the window, and checks that each integer point drawn lies inside.
"""

from math import atan2, cos, pi, sin

from mhb.figlib import figure

W = 7.0
ZEROS = [0, pi / 2, 3 * pi / 4, pi, 3 * pi / 2, 7 * pi / 4, 2 * pi]


def g(t):
    return cos(t) * sin(t) * (cos(t) + sin(t))


def radius(t):
    exit_r = W / max(abs(cos(t)), abs(sin(t)))
    v = abs(g(t))
    return exit_r if v == 0 else min(exit_r, (6 / v) ** (1 / 3))


def angles():
    """Angles from 0 to 2 pi, dense near the zeros of g, where the region runs out to the window."""
    out = set()
    for k in range(1440):
        out.add(2 * pi * k / 1440)
    for z in ZEROS:
        for j in range(1, 60):
            s = 10 ** (-4 + 3.5 * j / 60)
            out.update({(z + s) % (2 * pi), (z - s) % (2 * pi)})
        out.add(z % (2 * pi))
    return sorted(out)


POLY = [(radius(t) * cos(t), radius(t) * sin(t)) for t in angles()]
PTS = [(x, y) for x in range(-7, 8) for y in range(-7, 8) if abs(x * y * (x + y)) < 6]
assert (1, 1) in PTS and (1, -2) in PTS and (1, 2) not in PTS and (2, 2) not in PTS
for x, y in PTS:
    t = atan2(y, x) % (2 * pi)
    assert (x * x + y * y) ** 0.5 <= radius(t) + 1e-9
assert len(POLY) > 1500

ALT = ("A square window from -7 to 7 in both coordinates. A shaded region with a small blob round the origin and six thin "
       "arms that run out along the positive and negative x axis, y axis and the line x + y = 0 and get thinner far out. "
       "Dots mark the integer points inside: all points on the three lines and a few near the origin, such as (1, 1) "
       "and (1, -2).")


@figure("t8-dsub-region", size=(3.6, 3.4), alt=ALT)
def plot(c):
    c.view(-W - 0.6, W + 0.9, -W - 0.6, W + 0.9)
    c.region(POLY, color="accent", k=0.7)
    c.axes(-W, W, -W, W, xticks=[-5, 5], yticks=[-5, 5], over=0.5)
    c.line((0, 0), (1, -1), color="muted", width=0.4, dash="dashed")
    c.scatter(PTS, color="ink", r=1.4)
    c.label((-W + 0.3, W - 0.4), "x + y = 0", pos="right", size="footnotesize", halo=True)
