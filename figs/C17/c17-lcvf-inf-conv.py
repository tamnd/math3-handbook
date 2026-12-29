"""C17, Chapter 2, fig:lcvf-inf-conv. The strict epigraphs add: |x| inf-convolved with x^2/2 is the Huber function.

Left: the epigraph of |x|. Middle: the epigraph of x^2/2. Right: their sum, the epigraph of the Huber function
h(x) = x^2/2 for |x| <= 1 and |x| - 1/2 for |x| >= 1. The program computes inf_u (|x - u| + u^2/2) on a grid and
compares it with h, and checks that sums of points of the two epigraphs lie in the third.
"""

import numpy as np

from mhb.figlib import FULL, figure


def huber(x):
    return 0.5 * x * x if abs(x) <= 1 else abs(x) - 0.5


US = np.linspace(-6, 6, 120001)
for x in np.linspace(-3, 3, 61):
    assert abs(np.min(np.abs(x - US) + 0.5 * US * US) - huber(x)) < 1e-6, x
rng = np.random.default_rng(5)
for _ in range(500):
    p, q = rng.uniform(-2, 2, 2)
    s, t = abs(p) + rng.uniform(0, 1), 0.5 * q * q + rng.uniform(0, 1)
    assert s + t >= huber(p + q) - 1e-12
assert abs(huber(1.0) - 0.5) < 1e-15

X0, X1, Y1 = -2.6, 2.6, 2.6
ABS = [(x, abs(x)) for x in np.linspace(X0, X1, 3)]
SQ = [(x, 0.5 * x * x) for x in np.linspace(-np.sqrt(2 * Y1), np.sqrt(2 * Y1), 121)]
HUB = [(x, huber(x)) for x in np.linspace(X0, X1, 261)]
ALT = ("Three panels side by side, each with a shaded region above a curve. Left: above a V shape with its tip at "
       "the origin. Middle: above an upward parabola. Right: above a curve that is round near the origin and then "
       "straight with slopes 1 and -1, with dots where the round part meets the straight parts.")


def epi(p, pts, name):
    p.view(X0 - 0.2, X1 + 0.3, -0.5, Y1 + 0.4)
    p.region(pts + [(pts[-1][0], Y1), (pts[0][0], Y1)], color="accent")
    p.curve(pts, color="accent")
    p.axes(X0, X1, 0, Y1, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2])
    p.caption = name


@figure("c17-lcvf-inf-conv", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt=ALT)
def inf_conv(a, b, c):
    epi(a, ABS, r"$\operatorname{epi} \lvert x \rvert$")
    epi(b, SQ, r"$\operatorname{epi} \frac12 x^2$")
    epi(c, HUB, "the sum: the epigraph of Huber")
    c.point((-1, 0.5), r=1.5)
    c.point((1, 0.5), r=1.5)
