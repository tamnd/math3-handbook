"""G8, Chapter 3, fig:rgeo-torus-line.

Two geodesics on the torus R^2/Z^2, drawn in the unit square. (a) The slope 2/3: the line closes after three times
across, with the length sqrt(3^2 + 2^2) = 3.6056. (b) The slope (sqrt 5 - 1)/2 = 0.6180, for 0 <= x <= 25.

The program cuts the lines at the sides of the square. It checks the length of (a), and that the 25 heights of (b) at
x = 0 are different, with the largest gap 0.0557 or less.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

G = (math.sqrt(5) - 1) / 2


def pieces(m, T):
    """The segments of the line y = m x, 0 <= x <= T, in the unit square."""
    cuts = sorted({float(k) for k in range(T + 1)} | {k / m for k in range(int(m * T + 1e-9) + 1)})
    out = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a > 1e-9:
            i, j = math.floor((a + b) / 2), math.floor(m * (a + b) / 2)
            out.append(((a - i, m * a - j), (b - i, m * b - j)))
    return out


A, B = pieces(2 / 3, 3), pieces(G, 25)
assert abs(sum(math.dist(p, q) for p, q in A) - math.sqrt(13)) < 1e-12 and round(math.sqrt(13), 3) == 3.606
hs = np.sort([(k * G) % 1 for k in range(25)])
gaps = np.diff(np.append(hs, 1 + hs[0]))
assert gaps.min() > 0.02 and gaps.max() < 0.0558
ALT = ("Two unit squares. In the left one four segments of slope two thirds form a closed line on the torus. In the "
       "right one many parallel segments fill the square with nearly equal gaps.")


def square(ax, segments, width, label):
    ax.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=0.6)
    for p, q in segments:
        ax.path([p, q], color="accent", width=width)
    ax.arrow((0.42, -0.001), (0.56, -0.001), color="muted", width=0.6)
    ax.arrow((0.42, 1.001), (0.56, 1.001), color="muted", width=0.6)
    ax.arrow((-0.001, 0.42), (-0.001, 0.56), color="muted", width=0.6)
    ax.arrow((1.001, 0.42), (1.001, 0.56), color="muted", width=0.6)
    ax.caption = label


@figure("g8-rgeo-torus-line", size=(WIDE, 2.3), panels=2, alt=ALT)
def picture(a, b):
    square(a, A, 1.0, r"(a) $m = \frac23$")
    a.point((0, 0), r=1.4)
    square(b, B, 0.6, r"(b) $m = \frac{\sqrt5 - 1}{2}$")
    b.point((0, 0), r=1.4)
