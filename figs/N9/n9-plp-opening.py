"""N9, Chapter 3, fig:plp-opening. Isotherms of the square (0, 1)^2 with the top side at 1 and the other sides at 0.

u = sum over odd k of (4/(k pi)) sin(k pi x) sinh(k pi y)/sinh(k pi). The part of sinh(k pi y)/sinh(k pi) that decays
slowly is exp(-k pi (1 - y)), and its sum is (2/pi) arctan(sin(pi x)/sinh(pi (1 - y))). The program checks this form
against the series, checks that u = 1/4 at the center, and finds each isotherm by bisection, since u increases with y.
"""

import math

from mhb.figlib import WIDE, figure

PI = math.pi
LEVELS = (0.1, 0.25, 0.5, 0.75, 0.9)


def u(x, y):
    if y >= 1:
        return 1.0
    s = 2 / PI * math.atan2(math.sin(PI * x), math.sinh(PI * (1 - y)))
    for k in (1, 3, 5, 7, 9):
        a = k * PI
        s += 4 / a * math.sin(a * x) * (math.exp(-2 * a + a * y) - math.exp(-a * y)) / (math.exp(a) - math.exp(-a))
    return s


def series(x, y):
    return sum(4 / (k * PI) * math.sin(k * PI * x) * math.sinh(k * PI * y) / math.sinh(k * PI)
               for k in range(1, 200, 2))


for x, y in ((0.3, 0.6), (0.5, 0.8), (0.8, 0.2), (0.1, 0.7)):
    assert abs(u(x, y) - series(x, y)) < 1e-8
assert abs(u(0.5, 0.5) - 0.25) < 1e-10


def height(x, level):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if u(x, mid) < level else (lo, mid)
    return (lo + hi) / 2


assert abs(height(0.5, 0.25) - 0.5) < 1e-9
XS = [(1 - math.cos(PI * i / 120)) / 2 for i in range(1, 120)]

ALT = ("A square. Its top side is marked 1 and its other three sides are marked 0. Five curves run from the upper left "
       "corner to the upper right corner and hang down like chains. From the top they carry the values 0.9, 0.75, "
       "0.5, 0.25 and 0.1. The center of the square is a dot on the curve with the value 0.25.")


@figure("n9-plp-opening", size=(WIDE * 0.62, 2.45), aspect="equal", alt=ALT)
def opening(c):
    c.path([(0, 1), (0, 0), (1, 0), (1, 1)], color="ink", width=0.8)
    for level in LEVELS:
        pts = [(0, 1)] + [(x, height(x, level)) for x in XS] + [(1, 1)]
        c.path(pts, color="series2" if level == 0.25 else "series1", width=1.1 if level == 0.25 else 0.7)
        if level != 0.25:
            c.label((0.5, height(0.5, level)), f"{level}", pos="center", size="scriptsize", halo=True)
    c.path([(0, 1), (1, 1)], color="ink", width=1.8)
    c.point((0.5, 0.5), label=r"\frac14", pos="below", color="series2", size="footnotesize")
    c.label((0.5, 1), "u = 1", pos="above", size="footnotesize", gap=3)
    c.label((0.5, 0), "u = 0", pos="below", size="footnotesize", gap=3)
    c.label((0, 0.45), "u = 0", pos="left", size="footnotesize", gap=3)
    c.label((1, 0.45), "u = 0", pos="right", size="footnotesize", gap=3)
