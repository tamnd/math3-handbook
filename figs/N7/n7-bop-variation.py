"""N7, Chapter 3, fig:bop-variation. The function of bounded variation of the functional u -> int u - u(1/2).

The measure is Lebesgue measure minus the point mass at 1/2. Its function alpha(x) = nu([0, x]) is x on [0, 1/2) and
x - 1 on [1/2, 1]. Its total variation is 1/2 + 1 + 1/2 = 2. The program checks the variation on fine partitions,
and that the Riemann-Stieltjes sums of a few continuous u against alpha tend to int u - u(1/2).
"""

import math

from mhb.figlib import figure


def alpha(x):
    return x if x < 0.5 else x - 1


def variation(points):
    return sum(abs(alpha(q) - alpha(p)) for p, q in zip(points, points[1:]))


for n in (10, 101, 1000):
    pts = sorted(set([i / n for i in range(n + 1)] + [0.5, 0.5 - 1e-9]))
    assert abs(variation(pts) - 2) < 1e-8


def stieltjes(u, n):
    xs = [i / n for i in range(n + 1)]
    return sum(u((p + q) / 2) * (alpha(q) - alpha(p)) for p, q in zip(xs, xs[1:]))


for u, exact in [(lambda x: 1.0, 0.0), (lambda x: x * x, 1 / 3 - 1 / 4), (math.cos, math.sin(1) - math.cos(0.5))]:
    assert abs(stieltjes(u, 20001) - exact) < 1e-4

ALT = ("On the interval from 0 to 1, a function that rises with slope 1 from (0, 0) toward the point (1/2, 1/2), "
       "marked with a hollow dot, jumps down to the filled dot at (1/2, -1/2), and then rises with slope 1 again to "
       "(1, 0). A dashed vertical segment of length 1 shows the jump.")


@figure("n7-bop-variation", size=(3.4, 2.2), aspect="auto", alt=ALT)
def variation_fig(c):
    c.axes(0, 1.1, -0.65, 0.7, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0.5],
           yticklabels=[r"-\tfrac12", r"\tfrac12"], over=0.06)
    c.segment((0, 0), (0.5, 0.5), color="accent", width=1.3)
    c.segment((0.5, -0.5), (1, 0), color="accent", width=1.3)
    c.segment((0.5, 0.5), (0.5, 0.0), color="muted", width=0.6, dash="dashed")
    c.segment((0.5, -0.13), (0.5, -0.5), color="muted", width=0.6, dash="dashed")
    c.point((0.5, 0.5), r=1.8, color="accent", hollow=True)
    c.point((0.5, -0.5), r=1.8, color="accent")
    c.label((0.25, 0.25), r"\text{slope } 1", pos="above left", size="scriptsize", gap=2)
    c.label((0.5, -0.25), r"\text{jump } {-1}", pos="right", size="scriptsize", gap=3)
    c.label((0.85, alpha(0.85)), r"\alpha", pos="above left", size="footnotesize", color="accent", gap=2)
