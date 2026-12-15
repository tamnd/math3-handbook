"""N3, Chapter 5, fig:mcont-circle-bijection.

The map f(t) = (cos t, sin t) from [0, 2π) onto the unit circle S is a continuous bijection. Its inverse is not
continuous at the point (1, 0): the points f(t_n) with t_n = 2π - 1/n tend to f(0) = (1, 0), while t_n tends to 2π and
not to 0.

The method: the program checks that f is injective on a grid of [0, 2π) and that f(t_n) approaches (1, 0) while
|t_n - 0| stays above 5.7.
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return (math.cos(t), math.sin(t))


GRID = [2 * math.pi * k / 720 for k in range(720)]
PTS = {(round(f(t)[0], 9), round(f(t)[1], 9)) for t in GRID}
assert len(PTS) == len(GRID)
TN = [2 * math.pi - 1 / n for n in (2, 3, 4, 6, 9)]
for t in TN:
    assert t > 5.7
assert math.dist(f(TN[-1]), (1, 0)) < 0.12
L = 0.45
ALT = ("On the left, a horizontal segment from 0 to 2 pi with a filled dot at 0 and a hollow dot at 2 pi; several "
       "coloured points crowd towards 2 pi. An arrow labelled f leads to a circle on the right. The images of the "
       "coloured points lie on the circle just below the point (1, 0), which is the image of 0.")


@figure("n3-mcont-circle-bijection", size=(FULL, 1.8), alt=ALT)
def wrap(c):
    c.view(-0.3, 6.6, -1.25, 1.2)
    c.segment((0, 0), (2 * math.pi * L, 0), color="ink", width=1.2)
    c.point((0, 0), color="ink", r=1.6)
    c.point((2 * math.pi * L, 0), color="ink", r=1.6, hollow=True)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=3)
    c.label((2 * math.pi * L, 0), r"2\pi", pos="below", size="footnotesize", gap=3)
    for t in TN:
        c.point((t * L, 0), color="accent", r=1.1)
    c.label((TN[0] * L, 0), "t_n", pos="above", size="footnotesize", color="accent", gap=3)
    c.arrow((3.15, 0.0), (3.6, 0.0), color="ink", width=0.6)
    c.label((3.375, 0.0), "f", pos="above", size="footnotesize")
    cx = 4.7
    c.circle((cx, 0), 1.0, color="ink", width=1.0)
    c.point((cx + 1, 0), color="ink", r=1.6)
    c.label((cx + 1, 0), "f(0)", pos="right", size="footnotesize", gap=3)
    for t in TN:
        x, y = f(t)
        c.point((cx + x, y), color="accent", r=1.1)
    c.label((cx + f(TN[0])[0], f(TN[0])[1]), "f(t_n)", pos="below right", size="footnotesize", color="accent")
    c.label((cx, 0), "S", pos="center", size="footnotesize", color="muted")
