"""S24, Chapter 1, fig:twf-bounded (05-twf-features.md, def:twf-bounded).

Three panels on -4 <= x <= 4. Left: sin x stays in the shaded band -1 <= y <= 1. Middle: the logistic function
stays in the band 0 < y < 1. Right: x^2 leaves every band: the band -3 <= y <= 3 is shown, and the parabola
crosses its top at x = +-sqrt 3.
"""
import math

from mhb.figlib import FULL, figure, fmt

L = lambda x: 1 / (1 + math.exp(-x))
xs = [k / 10 for k in range(-40, 41)]
assert all(-1 <= math.sin(x) <= 1 for x in xs) and all(0 < L(x) < 1 for x in xs)
assert 4 ** 2 > 3 and math.isclose(math.sqrt(3) ** 2, 3)

ALT = ("Three small graphs. Left: a sine wave inside a shaded horizontal band from -1 to 1. Middle: the S-shaped "
       "logistic curve inside a shaded band from 0 to 1. Right: a parabola with its vertex at the origin and a "
       "shaded band from -3 to 3; the parabola leaves the band at the top on both sides.")


@figure("s24-twf-bounded", size=(FULL, 1.8), panels=3, aspect="auto", alt=ALT)
def bounded(a, b, c):
    for p, lo, hi in ((a, -1, 1), (b, 0, 1), (c, -3, 3)):
        p.view(-4.5, 5.3, -3.6, 4.4)
        p.region([(-4, lo), (4, lo), (4, hi), (-4, hi)], color="accent")
        p.segment((-4, lo), (4, lo), color="muted", dash="dashed", width=0.5)
        p.segment((-4, hi), (4, hi), color="muted", dash="dashed", width=0.5)
        ys = sorted({lo, hi} - {0})
        p.axes(-4, 4.4, -3.3, 3.9, xticks=[-2, 2], yticks=ys, yticklabels=[""] * len(ys), zero="", halo=True)
        for y in ys:   # off the dashed bound: outside the thin bands, inside the wide one (clear of the y)
            out = (y > 0) == (p is not c)
            p.label((0, y), fmt(y), pos="above left" if out else "below left", size="footnotesize", gap=2.6)
    a.function(math.sin, -4, 4, color="accent")
    a.caption = r"$y = \sin x$"
    b.function(L, -4, 4, color="accent")
    b.caption = "$y = L(x)$"
    c.function(lambda x: x * x, -1.97, 1.97, color="accent")
    c.caption = "$y = x^2$"
