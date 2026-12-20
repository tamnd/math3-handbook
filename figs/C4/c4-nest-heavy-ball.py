"""C4, Chapter 7, fig:nest-heavy-ball. The picture behind the name: a heavy ball rolls in a valley with friction.

The valley is f(x) = x^2/2 in one variable, so mu = L = 1. Panel (a) draws the graph of f and the positions of the
heavy ball x_{k+1} = x_k - alpha f'(x_k) + beta (x_k - x_{k-1}) with alpha = 0.1 and beta = 0.7, from
x_0 = x_{-1} = 2. The ball overshoots the bottom and swings back, as a ball with mass does. Panel (b) plots x_k
against k for the heavy ball and for gradient descent with the same step 0.1. Gradient descent gives x_k = 2 (0.9)^k
and creeps toward 0 from one side. The heavy ball satisfies x_{k+1} = 1.6 x_k - 0.7 x_{k-1}, whose characteristic
polynomial z^2 - 1.6 z + 0.7 has complex roots of modulus sqrt(0.7) = 0.837, so it oscillates with a decaying
amplitude, faster than 0.9^k. The program checks the recurrence, the first iterates 2, 1.8, 1.48, 1.108, the first
negative iterate x_7, the lowest point -0.308 at k = 10, and the moduli."""

import cmath
import math

from mhb.figlib import FULL, figure

ALPHA, BETA, X0 = 0.1, 0.7, 2.0


def heavy(n):
    xs, prev = [X0], X0
    for _ in range(n):
        x = xs[-1]
        xs.append(x - ALPHA * x + BETA * (x - prev))
        prev = x
    return xs


HB = heavy(40)
GD = [X0 * 0.9 ** k for k in range(41)]
assert [round(v, 3) for v in HB[:4]] == [2.0, 1.8, 1.48, 1.108]
assert all(abs(HB[k + 1] - (1.6 * HB[k] - 0.7 * HB[k - 1])) < 1e-12 for k in range(1, 40))
assert min(k for k, v in enumerate(HB) if v < 0) == 7
assert min(HB) == HB[10] and round(HB[10], 3) == -0.308
roots = [(1.6 + s * cmath.sqrt(1.6 ** 2 - 2.8)) / 2 for s in (1, -1)]
assert all(abs(abs(r) - math.sqrt(0.7)) < 1e-12 for r in roots) and abs(roots[0].imag) > 0.1
assert abs(HB[30]) < GD[30] / 10

SHOW = 10
ALT = ("Two panels. (a) The parabola y = x^2/2 for x from -0.9 to 2.1, with eleven dots on it, the positions x_0 to x_10 "
       "of the heavy ball: from x_0 = 2 the dots move down the right side, pass the bottom at 0 between x_6 and x_7, "
       "and go up the left side to about -0.31 at x_10. (b) x_k against k from 0 to 40: the gradient descent curve "
       "falls smoothly from 2 and is still above 0 at k = 40; the heavy ball curve falls faster, crosses 0 near k = 7, "
       "and swings above and below 0 with a shrinking amplitude.")


@figure("c4-nest-heavy-ball", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def heavy_ball(a, b):
    a.view(-1.0, 2.45, -0.3, 2.3)
    a.segment((-0.95, 0), (2.4, 0), color="muted", width=0.4)
    a.function(lambda x: x * x / 2, -0.9, 2.12, color="ink", width=0.9)
    for k in range(SHOW + 1):
        x = HB[k]
        a.point((x, x * x / 2), color="series3", r=1.8)
    for k, pos in ((0, "right"), (1, "below right"), (2, "below right"), (6, "above"), (10, "above left")):
        x = HB[k]
        a.label((x, x * x / 2), f"x_{{{k}}}", pos=pos, size="footnotesize", halo=True)
    a.point((0, 0), color="ink", r=1.2)
    a.label((0, 0), "x^*", pos="below", size="footnotesize")
    a.caption = r"the ball on the graph of $f$"
    b.view(-3, 44, -1.1, 2.4)
    b.axes(0, 42, -0.9, 2.0, xlabel="k", ylabel="", xticks=[0, 10, 20, 30, 40], yticks=[-0.5, 0, 0.5, 1, 1.5, 2],
           yticklabels=["-0.5", "", "0.5", "1", "1.5", "2"], over=1.5)
    b.polyline([(k, v) for k, v in enumerate(GD)], color="series1", width=1.0)
    b.polyline([(k, v) for k, v in enumerate(HB)], color="series3", width=1.0, dash="dashed")
    b.label((24, GD[24]), r"\text{gradient descent}", pos="above right", color="series1", size="footnotesize")
    b.label((9, HB[9]), r"\text{heavy ball}", pos="below right", color="series3", size="footnotesize")
    b.caption = r"$x_k$ against $k$"
