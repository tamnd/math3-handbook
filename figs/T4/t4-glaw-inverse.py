"""T4, Chapter 2, fig:glaw-inverse.

The inverse on y^2 = x^3 - 2. The vertical line x = 3 through P = (3, 5) meets the curve again at -P = (3, -5), and its
third point is the point O at infinity, drawn as arrows that leave the picture at the top and the bottom.

The method: the program checks that P and -P lie on the curve.
"""

import math

from mhb.figlib import HALF, figure


def g(x):
    return x ** 3 - 2


assert 5 ** 2 == g(3) and (-5) ** 2 == g(3)
ROOT = 2 ** (1 / 3)


def branch(x1, n=300):
    xs = [ROOT + (x1 - ROOT) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("A curve that opens to the right from a point on the x-axis. A vertical line at x = 3 passes through the point "
       "P on the upper half and the point -P on the lower half, and ends in arrows at the top and the bottom, both "
       "labelled O.")


@figure("t4-glaw-inverse", size=(HALF, 2.8), aspect="auto", alt=ALT)
def inverse(c):
    c.view(-0.6, 4.4, -8.6, 8.6)
    c.axes(0, 3.9, -7, 7, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[-5, 5], over=0.3)
    c.curve(branch(3.75))
    c.segment((3, -6.6), (3, 6.6), color="ink", width=0.6)
    c.arrow((3, 6.6), (3, 7.8), color="ink", width=0.6)
    c.arrow((3, -6.6), (3, -7.8), color="ink", width=0.6)
    c.label((3, 7.8), "O", pos="right")
    c.label((3, -7.8), "O", pos="right")
    c.point((3, 5), "P", pos="left")
    c.point((3, -5), "-P", pos="left")
