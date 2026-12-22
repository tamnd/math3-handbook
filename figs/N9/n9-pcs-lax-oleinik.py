"""N9, Chapter 10, fig:pcs-lax-oleinik. A(y) = (x - y)^2/(2t) + G(y) for g = 1 on [0, 1], at t = 4 and three x.

The program asserts the minimum points: y = 0 for x = 2.4, both y = 0 and y = x with the value 1 for x = 2 sqrt 2, and
y = x for x = 3.2.
"""

from math import sqrt

from mhb.figlib import FULL, figure

T = 4.0


def big_g(y):
    return min(max(y, 0.0), 1.0)


def action(y, x):
    return (x - y) ** 2 / (2 * T) + big_g(y)


XS = (2.4, 2 * sqrt(2), 3.2)
GRID = [k / 1000 for k in range(-3000, 7001)]
best = [min(GRID, key=lambda y, x=x: action(y, x)) for x in XS]
assert best[0] == 0 and abs(best[2] - 3.2) < 1e-9
assert abs(action(0, XS[1]) - 1) < 1e-12 and abs(action(XS[1], XS[1]) - 1) < 1e-12
assert min(action(y, XS[1]) for y in GRID) > 1 - 1e-12
assert action(0, 2.4) < 1 < action(0, 3.2)

ALT = ("Three panels with the graph of A over y. The graph has a sharp lowest point at y = 0, then a hump near y = 1, and "
       "a second smooth lowest point at y = x. In the first panel the point at 0 is lower, in the second both have the "
       "height 1, and in the third the smooth one is lower. The lowest points are marked with dots.")


@figure("n9-pcs-lax-oleinik", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def draw(*panels):
    names = ("$x = 2.4$", r"$x = 2\sqrt2$", "$x = 3.2$")
    for c, x, name in zip(panels, XS, names):
        c.axes(-0.9, 5, 0.5, 1.9, xlabel="y", ylabel="A", xticks=[1, x], xticklabels=["1", "x"], yticks=[],
               over=0.15, origin=(0, 0.5), zero="0")
        ys = sorted([-0.9 + 5.9 * k / 200 for k in range(201)] + [0.0, 1.0])
        pts = [(y, action(y, x)) for y in ys if action(y, x) <= 1.9]
        c.segment((-0.9, 1), (5, 1), color="muted", width=0.4, dash="dashed")
        c.path(pts, color="series1", width=1.3)
        c.label((5, 1), "1", pos="right", size="footnotesize", gap=2)
        low = min(action(0, x), action(x, x))
        for y in (0, x):
            if abs(action(y, x) - low) < 1e-9:
                c.point((y, action(y, x)), color="series2", r=2.2)
        c.caption = name
