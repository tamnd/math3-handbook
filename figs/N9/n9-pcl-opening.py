"""N9, Chapter 1, fig:pcl-opening. Three initial temperatures of a rod on [0, pi] and their shapes at t = 0.4.

The data are sin x, sin x + sin(3x)/2 and sin x - sin(2x)/2, and u_t = u_xx multiplies sin(kx) by exp(-k^2 t). The
program checks that the temperatures are 0 at the ends and not negative, checks the equation by differences at one
point, and checks that at t = 0.4 the factors of sin 2x and sin 3x, relative to sin x, are below 0.31 and 0.05.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
DATA = [{1: 1.0}, {1: 1.0, 3: 0.5}, {1: 1.0, 2: -0.5}]
T = 0.4


def u(k, x, t):
    return sum(a * math.exp(-m * m * t) * math.sin(m * x) for m, a in DATA[k].items())


for j in range(3):
    assert abs(u(j, 0, 0)) < 1e-12 and abs(u(j, PI, T)) < 1e-12
    assert all(u(j, i * PI / 500, t) > 0 for i in range(1, 500) for t in (0, T))
    h = 1e-4
    ut = (u(j, 1.1, T + h) - u(j, 1.1, T - h)) / (2 * h)
    uxx = (u(j, 1.1 + h, T) - 2 * u(j, 1.1, T) + u(j, 1.1 - h, T)) / h ** 2
    assert abs(ut - uxx) < 1e-5
assert math.exp(-3 * T) < 0.31 and math.exp(-8 * T) < 0.05

ALT = ("Two panels over the interval from 0 to pi. Left, at time 0: one arch of the sine, a curve with two humps, and "
       "a curve with one high hump on the right. Right, at time 0.4: the three curves are lower and all look almost "
       "like one arch; the third still leans to the right.")


@figure("n9-pcl-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    for c, t, cap in ((left, 0.0, "(a) $t = 0$"), (right, T, "(b) $t = 0.4$")):
        c.axes(0, PI + 0.1, 0, 1.4, xlabel="x", ylabel="", xticks=[PI], xticklabels=[r"\pi"], yticks=[1], over=0.15,
               zero="")
        for j, dash in enumerate(("solid", "dashed", "dotted")):
            c.function(lambda x, j=j, t=t: u(j, x, t), 0, PI, n=300, color=f"series{j + 1}", dash=dash)
        c.caption = cap
