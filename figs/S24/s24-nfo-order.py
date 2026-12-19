"""S24, Chapter 2, fig:nfo-order (03-nfo-compositions.md).

Left: y = sin^2 x on [0, 3 pi], between 0 and 1, period pi. Right: y = sin(x^2) on [0, 3 pi]; its zeros sqrt(k pi)
come closer together as x grows.
"""
import math

from mhb.figlib import WIDE, figure

assert all(abs(math.sin(x) ** 2 - (1 - math.cos(2 * x)) / 2) < 1e-12 for x in [0.3, 1.1, 2.9])
zeros = [math.sqrt(k * math.pi) for k in range(1, 6)]
gaps = [b - a for a, b in zip(zeros, zeros[1:])]
assert all(g2 < g1 for g1, g2 in zip(gaps, gaps[1:]))

ALT = ("Two graphs for x from 0 to 3 pi. Left: y = sin squared x is a row of equal humps between heights 0 and 1, "
       "touching the axis at 0, pi, 2 pi and 3 pi. Right: y = sin of x squared swings between minus 1 and 1, and its "
       "swings get narrower and narrower as x grows, so that near 3 pi they are packed close together.")


@figure("s24-nfo-order", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def order(a, b):
    X = 3 * math.pi
    tl = [r"\pi", r"2\pi", r"3\pi"]
    tk = [math.pi, 2 * math.pi, 3 * math.pi]
    a.axes(0, X + 1.0, -1.1, 1.1, xticks=tk, xticklabels=tl, yticks=[-1, 1])
    a.function(lambda x: math.sin(x) ** 2, 0, X, n=300)
    a.label((math.pi / 2, 1), r"y = \sin^2 x", pos="above right", size="footnotesize")
    b.axes(0, X + 1.0, -1.1, 1.1, xticks=tk, xticklabels=["", "", ""], yticks=[-1, 1])
    b.function(lambda x: math.sin(x * x), 0, X, n=2000, width=0.8)
    for x, t in zip(tk, tl):   # the curve crosses the tick labels, so they get a halo
        b.label((x, 0), t, pos="below", size="footnotesize", gap=2.6, halo=True)
    b.label((1.25, 1), r"y = \sin (x^2)", pos="above right", size="footnotesize")
