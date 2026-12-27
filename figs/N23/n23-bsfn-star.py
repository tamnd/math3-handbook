"""N23, Chapter 9, fig:bsfn-star. The intensity in the image of a star, (2 J_1(x)/x)^2, on a logarithmic scale."""

import math

from mhb.figlib import FULL, figure


def j1(x):
    t, s, m = x / 2, 0.0, 0
    while m < 80:
        s += t
        m += 1
        t *= -x * x / 4 / (m * (1 + m))
    return s


def zero(a, b):
    for _ in range(60):
        c = (a + b) / 2
        a, b = (a, c) if j1(a) * j1(c) <= 0 else (c, b)
    return (a + b) / 2


def lg(x):
    return 2 * math.log10(abs(2 * j1(x) / x)) if x else 0.0


FLOOR = -6.0
RINGS = [zero((k + 0.25) * math.pi - 0.4, (k + 0.25) * math.pi + 0.4) for k in range(1, 7)]
assert [round(r, 4) for r in RINGS[:3]] == [3.8317, 7.0156, 10.1735]
assert RINGS[5] < 20 < zero(22.3, 23.1)
assert abs(10 ** lg(5.13562230184) - 0.0174978628) < 1e-9 and abs(10 ** lg(8.41724414) - 0.0041579964) < 1e-9

ALT = ("A curve that starts at the height 1 for x = 0 and goes down in arches. Between the arches it goes down to the bottom "
       "of the picture at six dashed vertical lines, near 3.83, 7.02, 10.17, 13.32, 16.47 and 19.62. The tops of the arches "
       "are lower and lower, from 0.0175 to about 0.0004.")


@figure("n23-bsfn-star", size=(FULL * 0.9, 2.6), aspect="auto", alt=ALT)
def star(c):
    c.axes(0, 20, FLOOR, 0, xlabel="x", ylabel="", xticks=[5, 10, 15, 20], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.3, zero="", origin=(0, FLOOR))
    for r in RINGS:
        c.segment((r, FLOOR), (r, 0), color="muted", width=0.5, dash="dashed")
    ends = [0.0] + RINGS + [20.0]
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        xs = [a + (b - a) * (1 - math.cos(math.pi * j / 240)) / 2 for j in range(241)]
        pts = [(x, lg(x)) for x in xs if (x == 0 or min(abs(x - r) for r in RINGS) > 1e-9) and lg(x) > FLOOR]
        if i:
            pts = [(a, FLOOR)] + pts
        if b != 20.0:
            pts = pts + [(b, FLOOR)]
        c.path(pts, color="series1", width=1.3)
