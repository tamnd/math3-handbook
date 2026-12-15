"""N1, Chapter 7, fig:der-ck-ladder. The function |x|^3 and its first two derivatives.

(a) |x|^3, (b) its derivative 3x|x|, (c) its second derivative 6|x|, with a corner at 0. The program checks the
derivatives with difference quotients away from 0 and at 0.
"""

from mhb.figlib import FULL, figure, style


def f0(x):
    return abs(x) ** 3


def f1(x):
    return 3 * x * abs(x)


def f2(x):
    return 6 * abs(x)


h = 1e-5
for x in (-0.8, -0.3, 0.4, 0.9):
    assert abs((f0(x + h) - f0(x - h)) / (2 * h) - f1(x)) < 1e-6
    assert abs((f1(x + h) - f1(x - h)) / (2 * h) - f2(x)) < 1e-6
assert abs(f0(h) / h) < 1e-9 and abs(f1(h) / h) < 1e-4
assert f2(h) / h == 6 and f2(-h) / -h == -6


@figure("n1-ck-ladder", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three small graphs. Left: a flat-bottomed cup. Middle: an S-shaped curve through the origin, flat there. Right: a V-shape with a corner at the origin.")
def ck_ladder(a, b, c):
    panels = ((a, f0, "$|x|^3$", (-0.8, 1.7), [1]), (b, f1, "$3x|x|$", (-4, 4.2), [-3, 3]), (c, f2, "$6|x|$", (-1.6, 7.6), [3, 6]))
    for p, g, name, (y0, y1), yt in panels:
        p.axes(-1.25, 1.25, y0, y1, xticks=[-1, 1], yticks=yt)
        p.function(g, -1.1, 1.1, color="accent" if g is f2 else "ink", width=style.CURVE)
        p.caption = name
