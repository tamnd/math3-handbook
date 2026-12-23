"""T3, Chapter 6, fig:anzr-regions. The three widths of Section 6.8 with constants 1, against log t.

The program finds the place where the second and the third width are equal. With v = log log t this is v^4 = e^v."""

from math import exp, log, log10

from mhb.figlib import FULL, figure

WIDTH = [lambda x: 1 / x, lambda x: log(x) / x, lambda x: x ** (-2 / 3) * log(x) ** (-1 / 3)]
v = 8.6
for _ in range(200):
    v = 4 * log(v)
CROSS = exp(v)
assert abs(v ** 4 / CROSS - 1) < 1e-12 and 5503 < CROSS < 5505
X = [10 ** (1 + 5 * k / 200) for k in range(201)]
for x in X:
    a, b, c3 = (w(x) for w in WIDTH)
    assert a < min(b, c3) and (b > c3) == (x < CROSS)
P = [[(log10(x), log10(w(x))) for x in X] for w in WIDTH]
ALT = ("Three falling curves on logarithmic scales. The horizontal axis shows log t from 10 to a million, the vertical "
       "axis the width from 1 down to one millionth. The solid curve is a straight line and the lowest one. The dashed "
       "curve is the highest one at first. A dot marks the point near log t = 5500 where the dotted curve crosses it, and "
       "from there the dotted curve is the highest one.")


@figure("t3-anzr-regions", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def regions(c):
    c.axes(1, 6, -6, 0, xlabel=r"\log t", ylabel="", xticks=range(1, 7), origin=(1, -6), over=0.12, zero="",
           xticklabels=["10"] + [f"10^{{{k}}}" for k in range(2, 7)], yticks=[-6, -4, -2, 0],
           yticklabels=[r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"])
    for pts, col, dash in zip(P, ("series1", "series2", "series3"), ("solid", "dashed", "dotted"), strict=True):
        c.curve(pts, color=col, dash=dash, width=1.3)
    c.point((log10(CROSS), log10(WIDTH[1](CROSS))), color="ink", r=1.8)
