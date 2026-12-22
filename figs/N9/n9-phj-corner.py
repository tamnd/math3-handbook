"""N9, Chapter 9, fig:phj-corner. Two solutions of u_t + (u_x)^2/2 = 0, with g = |x| and with g = -|x|.

The program asserts that the formulas are the minimum over y of (x - y)^2/(2t) + g(y), on a fine grid.
"""

from mhb.figlib import FULL, figure


def a(x, t):
    x = abs(x)
    return x - t / 2 if x >= t else x * x / (2 * t)


def b(x, t):
    return -abs(x) - t / 2


YS = [k / 100 for k in range(-700, 701)]
for t in (1, 2):
    for x in (-3, -1.5, -0.4, 0, 0.7, 2, 3):
        assert abs(min((x - y) ** 2 / (2 * t) + abs(y) for y in YS) - a(x, t)) < 1e-12
        assert abs(min((x - y) ** 2 / (2 * t) - abs(y) for y in YS) - b(x, t)) < 1e-12

XM = 3.0
COL = {0: "ink", 1: "muted", 2: "accent"}
ALT = ("Two panels with three graphs each, for the times 0, 1 and 2. (a) The graph at the time 0 has a sharp corner at "
       "the bottom. The later graphs are round there and lower at the sides. (b) All three graphs have a sharp corner at "
       "the top, and each later graph is the first one moved down.")


@figure("n9-phj-corner", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    left.axes(-3.4, 3.9, 0, 3.2, xlabel="x", ylabel="u", xticks=[-2, 2], yticks=[1, 2], over=0.2)
    right.axes(-3.4, 3.9, -4.1, 0.3, xlabel="x", ylabel="u", xticks=[], yticks=[-2, -3], over=0.2, bare="0")
    for t in (0, 1, 2):
        n = 120
        xs = [-XM + 2 * XM * k / n for k in range(n + 1)]
        left.path([(x, a(x, t)) for x in xs], color=COL[t], width=1.3)
        right.path([(-XM, b(XM, t)), (0, b(0, t)), (XM, b(XM, t))], color=COL[t], width=1.3)
        left.label((XM, a(XM, t)), f"t = {t}", pos="right", size="scriptsize", color=COL[t], gap=2)
        right.label((XM, b(XM, t)), f"t = {t}", pos="right", size="scriptsize", color=COL[t], gap=2)
