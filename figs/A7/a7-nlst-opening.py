"""A7, Chapter 6, fig:nlst-opening. The zeros of x^2 + y^2 + 1 in the real plane and in a real slice of C^2.

Left: the real plane, with no zero. Right: the slice of the points (s, it) with s and t real, where the equation reads
t^2 - s^2 = 1. The program checks that x^2 + y^2 + 1 is at least 1 on a grid of real points, that every drawn point of
the hyperbola gives a complex zero, and that (0, i) and (0, -i) are zeros.
"""

import math

from mhb.figlib import WIDE, figure


def f(x, y):
    return x * x + y * y + 1


assert all(f(a / 5, b / 5) >= 1 for a in range(-15, 16) for b in range(-15, 16))
R = 2.2
BRANCH = [(s, math.sqrt(1 + s * s)) for s in [-1.9 + 3.8 * k / 80 for k in range(81)]]
for s, t in BRANCH:
    assert abs(f(complex(s), 1j * t)) < 1e-12 and abs(f(complex(s), -1j * t)) < 1e-12
assert f(0, 1j) == 0 and f(0, -1j) == 0

ALT = ("Two coordinate planes. The left one, with axes x and y, is empty and carries the words 'no real point'. The "
       "right one, with axes s and t, shows a hyperbola with one branch above and one below the s-axis, through the "
       "marked points (0, i) and (0, -i).")

COL = "accent"


def axes(c, h, v):
    c.arrow((-R, 0), (R, 0), color="muted", width=0.5)
    c.arrow((0, -R), (0, R), color="muted", width=0.5)
    c.label((R, 0), h, pos="right", size="footnotesize")
    c.label((0, R), v, pos="above", size="footnotesize")


@figure("a7-nlst-opening", size=(WIDE, 2.2), panels=2, alt=ALT)
def opening(real, slice_):
    axes(real, "x", "y")
    real.text((1.15, 1.2), "no real point", pos="center", size="footnotesize")
    axes(slice_, "s", "t")
    slice_.curve(BRANCH, color=COL)
    slice_.curve([(s, -t) for s, t in BRANCH], color=COL)
    slice_.point((0, 1), r"(0, i)", pos="below right", color=COL, size="footnotesize")
    slice_.point((0, -1), r"(0, -i)", pos="above right", color=COL, size="footnotesize")
