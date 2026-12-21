"""N7, Chapter 8, fig:sptr-approximate. Approximate eigenvectors of the multiplication M for z = 1/2.

f_n is sqrt(n) on the interval I_n of length 1/n centred at 1/2, and 0 elsewhere, so ||f_n|| = 1. Its image under
1/2 - M is (1/2 - x) f_n(x), with the norm 1/(n sqrt(12)). The program checks both norms by the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

NS = [2, 4, 8]
STEPS = 20000


def f(n, x):
    return math.sqrt(n) if abs(x - 0.5) <= 1 / (2 * n) else 0.0


def g(n, x):
    return (0.5 - x) * f(n, x)


def l2(h):
    return math.sqrt(sum(h((i + 0.5) / STEPS) ** 2 for i in range(STEPS)) / STEPS)


for n in NS:
    assert abs(l2(lambda x: f(n, x)) - 1) < 1e-3
    assert abs(l2(lambda x: g(n, x)) - 1 / (n * math.sqrt(12))) < 1e-3

ALT = ("Two panels over the interval from 0 to 1. Left: three step functions centred at 1/2, of the heights "
       "about 1.41, 2 and 2.83 on intervals of the lengths 1/2, 1/4 and 1/8, so the taller ones are narrower. "
       "Right: their images, three line segments through the point (1/2, 0), falling from left to right, each on "
       "the same interval as its step function. The segments are short and stay close to 0.")


def steps(c, n, **kw):
    a, b = 0.5 - 1 / (2 * n), 0.5 + 1 / (2 * n)
    h = math.sqrt(n)
    c.path([(0, 0), (a, 0), (a, h), (b, h), (b, 0), (1, 0)], **kw)


@figure("n7-sptr-approximate", size=(FULL * 0.8, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def approximate(left, right):
    left.axes(0, 1.08, 0, 3.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06)
    right.axes(0, 1.08, -0.4, 0.4, xlabel="x", ylabel="", xticks=[1], yticks=[-0.25, 0.25], over=0.06)
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        steps(left, n, color=col, width=0.9)
        left.label((0.5 + 1 / (2 * n), math.sqrt(n)), f"f_{n}", pos="right", size="scriptsize", color=col, gap=2)
        a, b = 0.5 - 1 / (2 * n), 0.5 + 1 / (2 * n)
        right.segment((a, g(n, a)), (b, g(n, b)), color=col, width=0.9)
    right.segment((0, 0), (1, 0), color="muted", width=0.5)
