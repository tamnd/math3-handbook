"""F1, Chapter 5, fig:fun-image-preimage. Image and preimage for f(x) = x^2 on the real line.

(a) The image of the interval [-1, 2] on the x-axis is the interval [0, 4] on the y-axis. (b) The preimage of the
interval [1, 4] on the y-axis is [-2, -1] together with [1, 2] on the x-axis. The method: the program samples f on
[-1, 2] and checks that the least and the largest value are 0 and 4, and checks that x^2 lies in [1, 4] exactly when
|x| lies in [1, 2] on a grid of x.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def f(x):
    return x * x


xs = np.linspace(-1, 2, 3001)
assert abs(f(xs).min()) < 1e-12 and abs(f(xs).max() - 4) < 1e-12
grid = np.linspace(-2.5, 2.5, 5001)
assert all(((1 <= f(x) <= 4) == (1 <= abs(x) <= 2)) for x in grid)

ALT = ("Two panels with the parabola y = x^2. (a) A thick segment from -1 to 2 on the x-axis, and the thick segment "
       "from 0 to 4 on the y-axis that it fills. (b) A thick segment from 1 to 4 on the y-axis, and the two thick "
       "segments from -2 to -1 and from 1 to 2 on the x-axis that map into it.")

LO, HI = -2.4, 2.4


def frame(c):
    c.axes(LO, HI, -0.4, 4.4, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    c.function(f, -2.1, 2.1, color="muted", width=style.CURVE)


def thick(c, p, q, color="accent"):
    c.segment(p, q, color=color, width=2.6)
    c.point(p, color=color, r=2.0)
    c.point(q, color=color, r=2.0)


@figure("f1-image-preimage", size=(FULL, 2.3), panels=2, alt=ALT)
def image_preimage(a, b):
    frame(a)
    thick(a, (-1, 0), (2, 0))
    thick(a, (0, 0), (0, 4), color="ink")
    a.function(f, -1.0, 2.0, color="accent", width=style.CURVE)
    for x in (-1, 2):
        a.segment((x, 0), (x, f(x)), color="muted", dash="dashed")
        a.segment((x, f(x)), (0, f(x)), color="muted", dash="dashed")
    frame(b)
    thick(b, (0, 1), (0, 4))
    for s in (-1, 1):
        thick(b, (s * 1, 0), (s * 2, 0), color="ink")
        b.function(f, min(s, 2 * s), max(s, 2 * s), color="accent", width=style.CURVE)
    for y in (1, 4):
        b.segment((-np.sqrt(y), y), (np.sqrt(y), y), color="muted", dash="dashed")
        for s in (-1, 1):
            b.segment((s * np.sqrt(y), y), (s * np.sqrt(y), 0), color="muted", dash="dashed")
    a.caption = r"$f([-1, 2]) = [0, 4]$"
    b.caption = r"$f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$"
