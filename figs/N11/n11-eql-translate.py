"""N11, Chapter 11, fig:eql-translate. A disc and its translate, and the profiles of a solution and its translate.

In (b) the solution is the harmonic function (1 + x^2 - y^2)/2 on the axis y = 0. The program checks that the
difference has its largest value at an end of the common part.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

T = 0.5


def u(z):
    return (1 + z * z) / 2 + 0.2 * z


Z = [-1 + (2 - T) * i / 100 for i in range(101)]
GAP = [u(z + T) - u(z) for z in Z]
assert max(map(abs, GAP)) == GAP[-1]

ALT = ("Two pictures. (a) Two circles of the same size, one moved to the left. Their common part is shaded. An "
       "arrow goes from a point z on the boundary of the common part to a point on the first circle. (b) Two "
       "convex curves over the common interval. The vertical distance between them is marked at the right end, "
       "where it is largest.")


@figure("n11-eql-translate", size=(FULL * 0.95, 2.3), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    one.view(-1.75, 1.3, -1.1, 1.1)
    b = math.acos(T / 2)
    right = [(math.cos(t) - T, math.sin(t)) for t in (-b + 2 * b * i / 60 for i in range(61))]
    left = [(-x - T, y) for x, y in reversed(right)]
    one.polygon(right + left, fill=tint("accent", 0.85), color=None, layer=0)
    for s, col in ((0, "ink"), (-T, "accent")):
        ring = [(math.cos(math.pi * i / 90) + s, math.sin(math.pi * i / 90)) for i in range(180)]
        one.polygon(ring, color=col, width=1.1)
    t = 0.75
    z = (math.cos(t) - T, math.sin(t))
    one.arrow(z, (z[0] + T, z[1]), color="ink", width=0.9)
    one.point(z, color="ink", r=2)
    one.label(z, "z", pos="below left")
    one.label((z[0] + T, z[1]), r"z + \tau", pos="above right", size="footnotesize")
    one.label((-0.25, -0.2), "V", pos="center")
    one.label((0.9, -0.62), "U", pos="right")
    one.label((-1.32, -0.62), r"U - \tau", pos="below left", size="footnotesize", color="accent")
    two.axes(-1.2, 1.1, -0.1, 1.6, xlabel="z", ylabel="", xticks=(), yticks=(), origin=(-1.2, -0.1), zero="", over=0.08)
    two.path([(-1 + i / 50, u(-1 + i / 50)) for i in range(101)], color="ink", width=1.3)
    two.path([(z - T, u(z)) for z in (-1 + i / 50 for i in range(101)) if z - T >= -1.05], color="accent", width=1.3)
    e = 1 - T
    for z in (-1, e):
        two.segment((z, -0.1), (z, u(z + T) if z == e else u(-1)), color="muted", width=0.5, dash="dotted")
    two.segment((e, u(e)), (e, u(1)), color="ink", width=1.8)
    two.label((-0.25, -0.1), "V", pos="below")
    two.label((0.85, u(0.85)), "u(z)", pos="below right", size="footnotesize")
    two.label((0.25, u(0.25 + T)), r"u(z + \tau)", pos="above left", size="footnotesize", color="accent")
