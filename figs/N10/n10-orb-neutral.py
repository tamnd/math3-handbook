"""N10, Chapter 1, fig:orb-neutral. Two neutral fixed points at 0, where f'(0) = 1.

(a) f(x) = x + x^2 on [-0.6, 0.3]: from x_0 = -0.5 the orbit increases to 0 slowly, about like -1/n, and from
x_0 = 0.06 it increases away from 0. (b) g(x) = sin x on [0, 1.4]: from x_0 = 1.3 the orbit decreases to 0, about
like sqrt(3/n). The program checks the monotonicity and the rates: n x_n -> -1 for (a) and n x_n^2 -> 3 for (b),
to 10% at n = 2000 and n = 20000.
"""

import math

from n10kit import draw_graph, orbit

from mhb.figlib import FULL, figure, style


def f(x):
    return x + x * x


A = orbit(f, -0.5, 12)
assert all(a < b < 0 for a, b in zip(A, A[1:]))
A2 = orbit(f, 0.06, 6)
assert all(a < b for a, b in zip(A2, A2[1:]))
assert abs(2000 * orbit(f, -0.5, 2000)[-1] + 1) < 0.1
B = orbit(math.sin, 1.3, 10)
assert all(0 < b < a for a, b in zip(B, B[1:]))
assert abs(20000 * orbit(math.sin, 1.3, 20000)[-1] ** 2 - 3) < 0.3


def web(c, xs):
    pts = [(xs[0], xs[0])]
    for x, y in zip(xs, xs[1:]):
        pts += [(x, y), (y, y)]
    c.path(pts, color="accent", width=style.VECTOR)


ALT = ("Two graphs that touch the dashed diagonal at the origin. Left: a parabola-like curve x + x squared lies above "
       "the diagonal on both sides of 0; a staircase from -0.5 climbs towards 0 in shrinking steps, and a short "
       "staircase from just right of 0 climbs away. Right: the sine curve lies below the diagonal; a staircase from "
       "1.3 walks down towards 0 in shrinking steps.")


@figure("n10-orb-neutral", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def neutral(a, b):
    a.view(-0.62, 0.36, -0.62, 0.36)
    a.axes(-0.6, 0.3, -0.6, 0.3, xlabel="x", ylabel="", xticks=[-0.5], yticks=[-0.5], over=0.03, zero="")
    a.path([(-0.6, -0.6), (0.3, 0.3)], color="muted", width=style.CTRL, dash="dashed")
    draw_graph(a, f, -0.6, 0.3, ylo=-0.6, yhi=0.3)
    web(a, A)
    web(a, A2)
    a.caption = r"$x \mapsto x + x^2$"
    b.view(-0.08, 1.5, -0.08, 1.5)
    b.axes(0, 1.4, 0, 1.4, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.05)
    b.path([(0, 0), (1.4, 1.4)], color="muted", width=style.CTRL, dash="dashed")
    draw_graph(b, math.sin, 0, 1.4, ylo=0, yhi=1.4)
    web(b, B)
    b.caption = r"$x \mapsto \sin x$"
