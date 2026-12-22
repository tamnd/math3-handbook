"""N9, Chapter 7, fig:psv-opening. A rod with both ends at 0 that cools, its three waves, and their sizes.

u(x, t) = sum of b_k e^{-(k pi)^2 t} sin(k pi x) with b = (1, 3/5, 2/5). The program checks that u is positive inside at
the four times, and that at t = 0.1 the second wave has less than 4 percent of the size of the first.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
B = {1: 1.0, 2: 0.6, 3: 0.4}
TIMES = ((0, "series1"), (0.01, "series2"), (0.03, "series3"), (0.1, "series4"))


def size(k, t):
    return B[k] * math.exp(-(k * PI) ** 2 * t)


def u(x, t):
    return sum(size(k, t) * math.sin(k * PI * x) for k in B)


assert all(u(i / 200, t) > 0 for i in range(1, 200) for t, _ in TIMES)
assert size(2, 0.1) < 0.04 * size(1, 0.1) and size(3, 0.1) < 1e-3
TOP = max(u(i / 1000, 0) for i in range(1001))
assert 1.5 < TOP < 1.65

ALT = ("Three panels. (a) Four curves over the rod from 0 to 1, for t = 0, 0.01, 0.03 and 0.1. The first has a high top "
       "on the left and a low shoulder on the right; the last is a low even arch. (b) Three sine waves with one, two "
       "and three half periods. (c) Three falling curves over the time from 0 to 0.1. The one for k = 3 falls "
       "fastest, the one for k = 1 slowest.")


@figure("n9-psv-opening", size=(FULL * 0.95, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    a.axes(0, 1, 0, 1.65, xlabel="x", ylabel="u", xticks=[0.5, 1], yticks=[0.5, 1, 1.5], over=0.1)
    for t, col in TIMES:
        a.function(lambda x, t=t: u(x, t), 0, 1, n=150, color=col, width=1.1)
    for (t, col), at in zip(TIMES, ((0.36, 1.52), (0.30, 0.975), (0.375, 0.675), (0.46, 0.26))):
        a.label(at, f"{t:g}", pos="center" if t else "right", size="scriptsize", color=col)
    b.axes(0, 1, -0.65, 1.1, xlabel="", ylabel="", xticks=[1], yticks=[-0.5, 0.5, 1], over=0.1, bare=("x1",))
    b.label((1.1, 0), "x", pos="right", gap=2)
    b.label((1.07, 0.11), "1", pos="center", size="footnotesize")
    for (k, col), x, dy in zip(((1, "series1"), (2, "series2"), (3, "series3")), (0.5, 0.75, 0.5), (0.1, -0.12, -0.1)):
        b.function(lambda x, k=k: B[k] * math.sin(k * PI * x), 0, 1, n=150, color=col, width=1.1)
        b.label((x, B[k] * math.sin(k * PI * x) + dy), f"k={k}", pos="center", size="scriptsize", color=col)
    c.axes(0, 1, 0, 1.1, xlabel="t", ylabel="", xticks=[0.5, 1], xticklabels=["0.05", "0.1"], yticks=[0.5, 1], over=0.1)
    for k, col, at in ((1, "series1", (0.68, 0.69)), (2, "series2", (0.55, 0.19)), (3, "series3", (0.2, -0.085))):
        c.function(lambda s, k=k: size(k, s / 10), 0, 1, n=150, color=col, width=1.1)
        c.label(at, f"k={k}", pos="center", size="scriptsize", color=col)
