"""N6, Chapter 7, fig:fub-bad-function. A function whose two iterated integrals differ.

Left: level curves of f(x, y) = (x^2 - y^2)/(x^2 + y^2)^2 on the unit square. In polar coordinates
f = cos(2 theta)/r^2, so the level curve f = c is r^2 = cos(2 theta)/c. The curves for c = 1, 2, 4, 8 lie below the
diagonal, where f > 0, and those for c = -1, -2, -4, -8 above it; f = 0 on the diagonal. Near the origin f is huge
of both signs. Right: the inner integrals F(x) = int_0^1 f(x, y) dy = 1/(1 + x^2) and
G(y) = int_0^1 f(x, y) dx = -1/(1 + y^2), with the areas pi/4 and -pi/4.

The program checks the polar form, and the two inner integrals at a few points by midpoint sums.
"""

import math

from mhb.figlib import FULL, figure


def f(x, y):
    return (x * x - y * y) / (x * x + y * y) ** 2


for t in (0.1, 0.5, 1.2):
    for r in (0.2, 0.9):
        assert abs(f(r * math.cos(t), r * math.sin(t)) - math.cos(2 * t) / r ** 2) < 1e-9
N = 200000
for s in (0.3, 0.7, 1.0):
    F = sum(f(s, (j + 0.5) / N) for j in range(N)) / N
    G = sum(f((j + 0.5) / N, s) for j in range(N)) / N
    assert abs(F - 1 / (1 + s * s)) < 1e-6 and abs(G + 1 / (1 + s * s)) < 1e-6, (s, F, G)
LEVELS = [1, 2, 4, 8]

ALT = ("Two panels. Left: the unit square with its diagonal, and four curves below the diagonal and four above it, "
       "mirror images of each other, each starting at the origin along the diagonal and bending back to an axis. "
       "Right: two graphs over [0, 1], one decreasing from 1 to 1/2 with the area under it shaded, the other its "
       "mirror image below the axis, rising from -1 to -1/2, with the area above it shaded.")


def level(c):
    """The level curve f = c inside the unit square, as polar points."""
    pts = []
    for k in range(400):
        t = (math.pi / 4) * k / 399
        if c < 0:
            t = math.pi / 2 - t
        q = math.cos(2 * t) / c
        if q <= 0:
            continue
        r = math.sqrt(q)
        x, y = r * math.cos(t), r * math.sin(t)
        if x <= 1 and y <= 1:
            pts.append((x, y))
    return pts


@figure("n6-fub-bad-function", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def bad(a, b):
    a.aspect = "equal"
    a.axes(0, 1, 0, 1, xticks=[1], yticks=[1], over=0.12)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.4)
    a.segment((0, 0), (1, 1), color="ink", width=0.6, dash="dashed")
    for c in LEVELS:
        a.path(level(c), color="series1", width=0.8)
        a.path(level(-c), color="series2", width=0.8)
    a.label((0.75, 0.25), "f > 0", pos="center", size="footnotesize")
    a.label((0.17, 0.8), "f < 0", pos="center", size="footnotesize")
    a.caption = "level curves of $f$"
    xs = [k / 200 for k in range(201)]
    b.axes(0, 1.05, -1.05, 1.05, xlabel="", ylabel="", xticks=[1], yticks=[-1, -0.5, 0.5, 1],
           yticklabels=["-1", r"-\tfrac12", r"\tfrac12", "1"], over=0.1)
    b.region([(0, 0)] + [(x, 1 / (1 + x * x)) for x in xs] + [(1, 0)], color="series1", k=0.8)
    b.region([(0, 0)] + [(x, -1 / (1 + x * x)) for x in xs] + [(1, 0)], color="series2", k=0.8)
    b.function(lambda x: 1 / (1 + x * x), 0, 1, color="series1", width=1.1)
    b.function(lambda x: -1 / (1 + x * x), 0, 1, color="series2", width=1.1)
    b.label((0.5, 0.4), r"\tfrac{\pi}{4}", pos="center", size="small")
    b.label((0.5, -0.4), r"-\tfrac{\pi}{4}", pos="center", size="small")
    b.label((1.0, 0.5), "F(x)", pos="right", size="footnotesize")
    b.label((1.0, -0.5), "G(y)", pos="right", size="footnotesize")
    b.caption = "the inner integrals"
