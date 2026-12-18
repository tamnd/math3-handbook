"""N6, Chapter 6, fig:mct-opening. Three ways to lose mass.

Left: the sliding bumps 1_[n, n+1]. Middle: the spikes n 1_(0, 1/n). Right: the plateaus (1/n) 1_[0, n]. Each is
drawn for n = 1, 2, 4 in the first three series colours. Each function has area 1, and each sequence tends to 0 at
every point.

The program checks that each rectangle has area 1.
"""

from mhb.figlib import FULL, figure

NS = (1, 2, 4)
COLOURS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "solid"]


def bump(n):
    return (n, n + 1, 1.0)


def spike(n):
    return (0.0, 1 / n, float(n))


def plateau(n):
    return (0.0, float(n), 1 / n)


for n in NS:
    for a, b, h in (bump(n), spike(n), plateau(n)):
        assert abs((b - a) * h - 1) < 1e-12

ALT = ("Three panels. Left: rectangles of height 1 over the intervals from 1 to 2, 2 to 3 and 4 to 5, sliding to the "
       "right. Middle: rectangles over the intervals from 0 to 1, 0 to one half and 0 to one quarter, of heights 1, 2 "
       "and 4, getting taller and thinner. Right: rectangles over the intervals from 0 to 1, 0 to 2 and 0 to 4, of "
       "heights 1, one half and one quarter, getting wider and lower.")


def rect(p, a, b, h, i):
    p.path([(a, 0), (a, h), (b, h), (b, 0)], color=COLOURS[i], width=1.2, dash=DASH[i])


@figure("n6-mct-opening", size=(FULL * 0.95, 1.8), panels=3, aspect="auto", alt=ALT)
def opening(left, middle, right):
    left.axes(0, 5.4, 0, 1.4, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1], over=0.2)
    for i, n in enumerate(NS):
        rect(left, *bump(n), i)
    left.caption = "sliding bumps"
    middle.axes(0, 1.2, 0, 4.6, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[1, 2, 4], over=0.2)
    for i, n in enumerate(NS):
        rect(middle, *spike(n), i)
    middle.caption = "spikes"
    right.axes(0, 4.6, 0, 1.4, xlabel="x", ylabel="", xticks=[1, 2, 4], yticks=[0.25, 0.5, 1], over=0.2)
    for i, n in enumerate(NS):
        rect(right, *plateau(n), i)
    right.caption = "spreading plateaus"
