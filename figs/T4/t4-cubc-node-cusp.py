"""T4, Chapter 1, fig:cubc-node-cusp. A node and a cusp.

The node y^2 = x^3 + x^2 is the image of t -> (t^2 - 1, t(t^2 - 1)), which passes through the origin at t = 1 and
t = -1. The cusp y^2 = x^3 is the image of t -> (t^2, t^3). The program checks both parametrizations at many
rational t with exact fractions.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint

for n in range(-40, 41):
    t = F(n, 10)
    x, y = t * t - 1, t * (t * t - 1)
    assert y * y == x ** 3 + x * x
    u, v = t * t, t ** 3
    assert v * v == u ** 3

ALT = ("Two panels. Left: the node y^2 = x^3 + x^2, a curve that crosses itself at the origin, with a loop over "
       "x from -1 to 0 and two branches going up and down to the right; the dashed lines y = x and y = -x are its "
       "two tangent lines at the origin. Right: the cusp y^2 = x^3, two branches meeting at a sharp point at the "
       "origin, with the x-axis as the single tangent line there.")


@figure("t4-cubc-node-cusp", size=(WIDE, 2.2), panels=2, aspect="equal", alt=ALT)
def plot(a, b):
    a.axes(-1.5, 1.6, -1.6, 1.6, xlabel="x", ylabel="y", xticks=[1], yticks=[], zero="", over=0.15)
    for s in (1, -1):
        a.segment((-1.3, -1.3 * s), (1.4, 1.4 * s), color=tint("ink", 0.7), width=0.6, dash="dashed")
    ts = [-1.42 + 2.84 * i / 300 for i in range(301)]
    a.curve([(t * t - 1, t * (t * t - 1)) for t in ts], color="accent")
    a.point((0, 0), color="ink")
    a.label((1.2, 1.25), r"y = x", pos="right", size="scriptsize")
    a.label((1.2, -1.25), r"y = -x", pos="right", size="scriptsize")
    b.axes(-0.6, 1.6, -1.6, 1.6, xlabel="x", ylabel="y", xticks=[1], yticks=[], zero="", over=0.15)
    b.segment((-0.6, 0), (1.5, 0), color=tint("ink", 0.7), width=1.0, dash="dashed")
    ts = [-1.16 + 2.32 * i / 300 for i in range(301)]
    b.curve([(t * t, t ** 3) for t in ts], color="accent")
    b.point((0, 0), color="ink")
    b.label((1.45, 0), r"y = 0", pos="above", size="scriptsize")
