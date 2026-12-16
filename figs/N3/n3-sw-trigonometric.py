"""N3, Chapter 14, fig:sw-trigonometric.

The triangle wave, equal to |theta| on [-pi, pi] and periodic with period 2 pi, with
S_1 = pi/2 - (4/pi) cos theta and S_5 = pi/2 - (4/pi)(cos theta + cos 3 theta / 9 + cos 5 theta / 25).

The method: the program checks on a grid that the largest errors are 0.2976 and 0.1052, taken at theta = 0
and theta = pi.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def tri(th):
    r = (th + PI) % (2 * PI) - PI
    return abs(r)


def s(n, th):
    return PI / 2 - 4 / PI * sum(math.cos(k * th) / k ** 2 for k in range(1, n + 1, 2))


GRID = [-PI + 2 * PI * j / 20000 for j in range(20001)]
E1 = max(abs(tri(t) - s(1, t)) for t in GRID)
E5 = max(abs(tri(t) - s(5, t)) for t in GRID)
assert round(E1, 4) == 0.2976 and round(E5, 4) == 0.1052
assert abs(abs(tri(0) - s(5, 0)) - E5) < 1e-9 and abs(abs(tri(PI) - s(5, PI)) - E5) < 1e-9
ALT = ("A periodic zigzag in grey over two periods, with sharp corners at the bottom (0) and at the top (pi). A "
       "cosine-shaped curve follows it loosely, and a second curve with more wiggles follows it closely, except "
       "near the corners, where it rounds them off.")


@figure("n3-sw-trigonometric", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def trigonometric(a):
    a.axes(-2 * PI - 0.2, 2 * PI + 0.2, -0.1, 3.6, xlabel=r"\theta", ylabel="",
           xticks=[-2 * PI, -PI, 0, PI, 2 * PI], yticks=[PI],
           xticklabels=[r"-2\pi", r"-\pi", "0", r"\pi", r"2\pi"], yticklabels=[r"\pi"])
    a.polyline([(k * PI, 0 if k % 2 == 0 else PI) for k in range(-2, 3)], color="muted", width=1.6)
    a.function(lambda t: s(1, t), -2 * PI, 2 * PI, n=400, color="series1", width=1.0)
    a.function(lambda t: s(5, t), -2 * PI, 2 * PI, n=600, color="series2", width=1.0)
    a.label((-PI, s(1, -PI)), "S_1", pos="below", size="footnotesize", color="series1")
    a.label((PI / 2 + 0.3, s(5, PI / 2 + 0.3)), "S_5", pos="below right", size="footnotesize", color="series2")
