"""N9, Chapter 7, fig:psv-bessel. The Bessel functions J_0, J_1 and J_2 on [0, 12] with their zeros.

J_m(x) is the mean of cos(m s - x sin s) over a period, computed with 64 points, which is exact to rounding here. The
zeros are found by bisection. The program asserts the first zeros 2.40483, 3.83171 and 5.13562.
"""

import math

from mhb.figlib import FULL, figure

END = 12.0


def bessel(m, x, n=64):
    return sum(math.cos(m * s - x * math.sin(s)) for s in (2 * math.pi * i / n for i in range(n))) / n


def zeros(m):
    out = []
    for i in range(1, 24):
        a, b = i / 2, (i + 1) / 2
        if (bessel(m, a) > 0) != (bessel(m, b) > 0):
            up = bessel(m, b) > 0
            for _ in range(50):
                c = (a + b) / 2
                a, b = (a, c) if (bessel(m, c) > 0) == up else (c, b)
            out.append((a + b) / 2)
    return out


Z = [zeros(m) for m in range(3)]
assert [f"{z[0]:.5f}" for z in Z] == ["2.40483", "3.83171", "5.13562"]
assert [len(z) for z in Z] == [4, 3, 3]

ALT = ("Three waves over the axis from 0 to 12. J_0 starts at 1, J_1 and J_2 start at 0. The waves become smaller to the "
       "right. Dots mark the zeros. The first ones are near 2.4 for J_0, 3.8 for J_1 and 5.1 for J_2.")


@figure("n9-psv-bessel", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, END, -0.45, 1.05, xlabel="", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[-0.4, 0.5, 1], over=0.12,
           halo=True)
    c.label((END + 0.12, 0), "x", pos="right", gap=2)
    for m, (col, dash) in enumerate((("series1", "solid"), ("series2", "dashed"), ("series3", "dotted"))):
        c.function(lambda x, m=m: bessel(m, x), 0, END, n=240, color=col, dash=dash, width=1.2)
        for z in Z[m]:
            c.point((z, 0), color=col, r=1.6)
    for m, x, col in ((0, 0.9, "series1"), (1, 2.0, "series2"), (2, 3.4, "series3")):
        c.label((x, bessel(m, x)), f"J_{m}", pos="above right", size="footnotesize", color=col, gap=3)
