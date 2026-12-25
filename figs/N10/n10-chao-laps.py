"""N10, Chapter 10, fig:chao-laps. The graphs of f^n for the logistic map f(x) = 3.83 x (1 - x), n = 1, 2, 3, 4, on
[0, 1] with the diagonal dashed.

A lap is a maximal interval on which f^n is monotone; the counts l(f^n) are 2, 4, 8 and 14. Up to n = 3 each lap
of f^(n-1) maps over 1/2 and so splits in two, but for n = 4 two of the eight laps of f^3 have images that miss 1/2,
and only six split. The program counts the laps twice, by alg:chao-laps (chaokit.laps, which follows the image
intervals) and by the changes of sign of the slope of f^n on a grid of 20001 points, and checks that both give
2, 4, 8, 14.
"""

from chaokit import laps

from mhb.figlib import FULL, figure, style

MU, NS, M = 3.83, (1, 2, 3, 4), 20000


def fn(x, n):
    for _ in range(n):
        x = MU * x * (1 - x)
    return x


def grid_laps(n):
    ys = [fn(k / M, n) for k in range(M + 1)]
    signs = [1 if b > a else -1 for a, b in zip(ys, ys[1:])]
    return 1 + sum(1 for s, t in zip(signs, signs[1:]) if s != t)


COUNTS = laps(MU, 4)
assert COUNTS == [2, 4, 8, 14] == [grid_laps(n) for n in NS]

ALT = ("Four unit squares side by side, each with the dashed diagonal and the graph of an iterate of the map: one "
       "hump for n = 1, two for n = 2, four for n = 3 and seven humps of the same height, with valleys of uneven "
       "depth, for n = 4, labelled with the lap numbers 2, 4, 8 and 14.")


@figure("n10-chao-laps", size=(FULL, 1.55), panels=4, alt=ALT)
def lap_graphs(*cs):
    for c, n, l in zip(cs, NS, COUNTS):
        c.view(-0.04, 1.04, -0.04, 1.04)
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.AXIS, closed=True)
        c.segment((0, 0), (1, 1), color="muted", dash="dashed", width=style.CTRL)
        s = 300 * n
        c.curve([(k / s, fn(k / s, n)) for k in range(s + 1)], color="accent")
        c.caption = (rf"$f^{n}$" if n > 1 else "$f$") + rf", $\ell = {l}$"
