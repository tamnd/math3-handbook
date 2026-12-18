"""N6, Chapter 8, fig:lsp-unit-balls. The unit balls of the plane for five norms.

The curves |x|^p + |y|^p = 1 for p = 1, 1.5, 2, 4, and the square max(|x|, |y|) = 1 for p = infinity. Each curve
meets the diagonal y = x at x = 2^(-1/p), so the balls grow with p.

The program checks that the points of each curve have norm 1 and that the diagonal points increase with p.
"""

import math

from mhb.figlib import figure

PS = [1, 1.5, 2, 4, math.inf]
COLOURS = ["series1", "series2", "series3", "series4", "series5"]
DASH = ["solid", "dashed", "dotted", "dash dot", "densely dashed"]


def norm(x, y, p):
    if p == math.inf:
        return max(abs(x), abs(y))
    return (abs(x) ** p + abs(y) ** p) ** (1 / p)


def ball(p, n=400):
    if p == math.inf:
        return [(1, -1), (1, 1), (-1, 1), (-1, -1)]
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        pts.append((math.copysign(abs(c) ** (2 / p), c), math.copysign(abs(s) ** (2 / p), s)))
    return pts


DIAG = [2 ** (-1 / p) if p != math.inf else 1.0 for p in PS]
for p in PS:
    assert all(abs(norm(x, y, p) - 1) < 1e-9 for x, y in ball(p))
assert all(DIAG[i] < DIAG[i + 1] for i in range(4))

ALT = ("Five closed curves around the origin of the plane, all through the points (1, 0), (0, 1), (-1, 0) and (0, -1). "
       "From the inside out: a square on its corner for p = 1, a rounded diamond for p = 1.5, the circle for p = 2, a "
       "rounded square for p = 4, and the square with corners (1, 1) and (-1, -1) for p = infinity.")

LABELS = ["1", "1.5", "2", "4", r"\infty"]


@figure("n6-lsp-unit-balls", size=(2.6, 2.6), alt=ALT)
def unit_balls(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1], zero="", over=0.1)
    for i, p in enumerate(PS):
        c.path(ball(p), color=COLOURS[i], width=1.1, dash=DASH[i], closed=True)
    for i in range(5):
        d = DIAG[i]
        if i % 2 == 0:
            c.label((d, d), f"p = {LABELS[i]}", pos="above right", size="scriptsize", color=COLOURS[i], gap=1.2)
        else:
            c.label((-d, d), f"p = {LABELS[i]}", pos="above left", size="scriptsize", color=COLOURS[i], gap=1.2)
