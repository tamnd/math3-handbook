"""N24, Chapter 5, fig:layr-double. The double layer potential of 1 + x_1/4 on the ellipse (2 cos t, sin t), for x_2 = 0.

On the ellipse the density is 1 + cos(t)/2. With z = (3w + 1/w)/2 the potential is -1 - x_1/6 inside and Re(1/w)/6
outside. The program compares both formulas with the integral, and the limits with K phi = -1/2 - cos(t)/12.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

_T = 2 * np.pi * np.arange(4000) / 4000


def integral(x):
    dx, dy = x - 2 * np.cos(_T), -np.sin(_T)
    k = (dx * np.cos(_T) + dy * 2 * np.sin(_T)) / (2 * np.pi * (dx ** 2 + dy ** 2))
    return (k * (1 + np.cos(_T) / 2)).mean() * 2 * np.pi


def outside(x):
    return 0.5 / (x + math.copysign(math.sqrt(x * x - 3), x))


def inside(x):
    return -1 - x / 6


for _x in (-3.5, -2.1, 2.05, 3.0):
    assert abs(integral(_x) - outside(_x)) < 1e-9
for _x in (-1.9, 0.0, 1.95):
    assert abs(integral(_x) - inside(_x)) < 1e-9
for _x, _phi in ((-2, 0.5), (2, 1.5)):
    assert abs(outside(_x) - inside(_x) - _phi) < 1e-12
    assert abs((outside(_x) + inside(_x)) / 2 - (-0.5 - _x / 24)) < 1e-12

ALT = ("The graph of a function on the line from -3.6 to 3.6 with two jumps. Outside the ellipse, for x less than "
       "-2, it falls from a value near 0 to -0.17 at -2. It jumps down by 0.5 to -0.67. Inside it is a straight "
       "line that falls to -1.33 at x = 2. There it jumps up by 1.5 to 0.17, and then it falls towards 0. Open "
       "circles mark the limits, and a dot in the middle between them marks the value of K phi at -2 and at 2.")


@figure("n24-layr-double", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def double(c):
    c.axes(-3.6, 3.6, -1.5, 0.45, xlabel="x_1", ylabel=r"D\varphi", xticks=[], yticks=[], over=0.12, zero="")
    for x in (-2, 2):
        c.segment((x, inside(x)), (x, outside(x)), color="muted", width=0.6, dash="dashed")
    c.function(outside, -3.6, -2, n=60, color="series1", width=1.3)
    c.function(outside, 2, 3.6, n=60, color="series1", width=1.3)
    c.segment((-2, inside(-2)), (2, inside(2)), color="series1", width=1.3)
    for x in (-2, 2):
        c.points([(x, inside(x)), (x, outside(x))], color="series1", hollow=True, r=1.9)
        c.label((x, 0), str(x), pos="above left" if x < 0 else "below left", size="scriptsize", gap=3)
        c.tick((x, 0), (0, 1))
        c.point((x, -0.5 - x / 24), r"K\varphi", pos="right", color="ink", r=1.9, size="scriptsize")
    c.point((0, -1), "-1", pos="above right", color="series1", r=1.5, size="scriptsize")
    c.label((-1, inside(-1)), "-1 - x_1/6", pos="below", size="scriptsize", color="series1", gap=4)
