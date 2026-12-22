"""N8, Chapter 11, fig:uncp-opening. Three Gaussians of different widths and their transforms.

f(x) = exp(-pi a x^2) has the transform a^(-1/2) exp(-pi xi^2/a). The program checks the transform against
Simpson's rule, the heights 2, 1, 1/2, and that the product of the widths at half height is
4 ln 2/pi = 0.8825 for a = 1/4, 1, 4.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def f(a, x):
    return math.exp(-PI * a * x * x)


def g(a, xi):
    return math.exp(-PI * xi * xi / a) / math.sqrt(a)


def simpson(h, a, b, m):
    d = (b - a) / m
    return (h(a) + h(b) + sum((4 if j % 2 else 2) * h(a + j * d) for j in range(1, m))) * d / 3


AS = (0.25, 1, 4)
W = {a: math.sqrt(math.log(2) / (PI * a)) for a in AS}       # half of the width of f at half height
V = {a: math.sqrt(a * math.log(2) / PI) for a in AS}         # the same for the transform
for a in AS:
    for xi in (0, 0.3, 0.9):
        assert abs(simpson(lambda x: f(a, x) * math.cos(2 * PI * x * xi), -9, 9, 4000) - g(a, xi)) < 1e-9
    assert abs(f(a, W[a]) - 0.5) < 1e-12 and abs(g(a, V[a]) - g(a, 0) / 2) < 1e-12
    assert round(4 * W[a] * V[a], 4) == round(4 * math.log(2) / PI, 4) == 0.8825
assert [g(a, 0) for a in AS] == [2, 1, 0.5]

ALT = ("Two panels. Left: the Gaussians exp(-pi a x^2) for a = 1/4, 1 and 4, all of height 1; the one for a = 4 is "
       "the narrowest. Right: their transforms, of the heights 2, 1 and 1/2; the one for a = 4 is the lowest and the "
       "widest. Dots mark each curve at half of its height, and the product of the two widths there is 0.8825 for "
       "every a.")
DASH = {0.25: "dashed", 1: "solid", 4: "densely dashed"}
COL = {0.25: "series1", 1: "series2", 4: "series3"}


@figure("n8-uncp-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-2.4, 2.4, 0, 1.15, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1],
              yticklabels=[r"\frac12", "1"], over=0.15, origin=(-2.4, 0))
    right.axes(-2.4, 2.4, 0, 2.2, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1, 2],
               yticklabels=[r"\frac12", "1", "2"], over=0.2, origin=(-2.4, 0))
    for c, h, w in ((left, f, W), (right, g, V)):
        for a in AS:
            c.function(lambda x, a=a, h=h: h(a, x), -2.4, 2.4, n=300, color=COL[a], width=1.0, dash=DASH[a])
            for s in (-1, 1):
                c.point((s * w[a], h(a, 0) / 2), color=COL[a], r=1.5)
    left.label((1.15, f(0.25, 1.15)), r"a = \tfrac14", pos="above right", size="scriptsize", color=COL[0.25], gap=2)
    left.label((-0.7, 0.93), "a = 1", pos="left", size="scriptsize", color=COL[1], gap=1)
    left.segment((-0.68, 0.93), (-0.17, f(1, 0.17)), color="muted", width=0.4)
    left.label((0.87, 0.125), "a = 4", pos="right", size="scriptsize", color=COL[4], gap=1)
    left.segment((0.85, 0.125), (0.42, f(4, 0.42)), color="muted", width=0.4)
    right.label((0.22, g(0.25, 0.22)), r"a = \tfrac14", pos="right", size="scriptsize", color=COL[0.25], gap=4)
    right.label((0.42, g(1, 0.42)), "a = 1", pos="above right", size="scriptsize", color=COL[1], gap=3)
    right.label((1.5, g(4, 1.5)), "a = 4", pos="above right", size="scriptsize", color=COL[4], gap=3)
