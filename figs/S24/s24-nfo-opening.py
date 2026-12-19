"""S24, Chapter 2, fig:nfo-opening (index.md).

Left: y = x + sin x with the line y = x (dashed) and the band y = x - 1, y = x + 1 (dotted).
Right: y = x sin x between the lines y = x and y = -x (dashed); it touches them where sin x = 1 or -1.
"""
import math

from mhb.figlib import WIDE, figure

X = 2 * math.pi
for x in [k * 0.1 for k in range(-63, 64)]:
    assert x - 1 - 1e-12 <= x + math.sin(x) <= x + 1 + 1e-12
    assert abs(x * math.sin(x)) <= abs(x) + 1e-12
assert abs(math.pi / 2 * math.sin(math.pi / 2) - math.pi / 2) < 1e-12

ALT = ("Two graphs side by side for x from minus 2 pi to 2 pi. Left: the curve y = x + sin x climbs like the dashed "
       "line y = x and wiggles around it, inside a band between two dotted parallel lines one unit above and below. "
       "Right: the curve y = x sin x is symmetric in the y-axis and swings between the dashed lines y = x and "
       "y = -x, with swings that grow away from 0.")


@figure("s24-nfo-opening", size=(WIDE, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    ticks = [-2 * math.pi, -math.pi, math.pi, 2 * math.pi]
    tl = [r"-2\pi", r"-\pi", r"\pi", r"2\pi"]
    a.axes(-X, X + 1.5, -7.5, 7.5, xticks=ticks, xticklabels=tl, yticks=[-6, -3, 3, 6], zero="")
    a.label((0, 0), "0", pos="below left", size="footnotesize", gap=2.6, halo=True)
    a.function(lambda x: x, -X, X, color="ink", dash="dashed")
    a.function(lambda x: x + 1, -X, X - 1, color="muted", dash="dotted")
    a.function(lambda x: x - 1, -X + 1, X, color="muted", dash="dotted")
    a.function(lambda x: x + math.sin(x), -X, X, n=400)
    a.label((-3.2, 4.8), r"y = x + \sin x", pos="center", size="footnotesize")
    b.axes(-X, X + 1.5, -7.5, 7.5, xticks=ticks, xticklabels=["", "", "", ""], yticks=[-6, -3, 3, 6], zero="")
    for x, t in [*zip(ticks, tl), (0, "0")]:   # the curve and the lines cross the numbers, so they get a halo
        b.label((x, 0), t, pos="below left" if x == 0 else "below", size="footnotesize", gap=2.6, halo=True)
    b.function(lambda x: x, -X, X, color="ink", dash="dashed")
    b.function(lambda x: -x, -X, X, color="ink", dash="dashed")
    b.function(lambda x: x * math.sin(x), -X, X, n=400)
    b.label((3.4, -6.9), r"y = x \sin x", pos="center", size="footnotesize")
