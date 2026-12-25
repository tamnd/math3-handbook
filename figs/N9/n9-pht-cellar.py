"""N9, Chapter 5, fig:pht-cellar. The yearly wave u = exp(-bx) cos(wt - bx) with 1/b = 3.5 m.

The program checks the equation u_t = k u_xx with k = w/(2 b^2) by difference quotients, and that the wave at 7 m has
the swing exp(-2) and comes 2/(2 pi) of a year late.
"""

import math

from mhb.figlib import FULL, figure

B = 1 / 3.5
W = 2 * math.pi                                  # the time in years
K = W / (2 * B * B)


def u(x, t):
    return math.exp(-B * x) * math.cos(W * t - B * x)


H = 1e-4
for x, t in ((1.0, 0.2), (5.0, 0.9)):
    ut = (u(x, t + H) - u(x, t - H)) / (2 * H)
    uxx = (u(x + H, t) - 2 * u(x, t) + u(x - H, t)) / (H * H)
    assert abs(ut - K * uxx) < 1e-3
assert abs(u(7, 2 / W) - math.exp(-2)) < 1e-12

ALT = ("Two panels. (a) Three waves with the period one year. The one at the surface has the swing 1. At 3.5 m the swing is "
       "0.37 and the wave comes about two months late. At 7 m the swing is 0.14 and the wave comes about four months late. "
       "(b) Four curves of the temperature against the depth, which grows downward, in the space between two dashed "
       "curves that come together with the depth.")


@figure("n9-pht-cellar", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def cellar(left, right):
    left.axes(0, 2, -1.1, 1.1, xlabel="t", ylabel="u", xticks=[1, 2], xticklabels=["", ""], yticks=[-1, 1], over=0.25)
    for year in (1, 2):
        left.label((year, 0), str(year), pos="below", size="footnotesize", gap=6)
    for x, col, name in ((0, "series2", r"0 \, \mathrm{m}"), (3.5, "ink", r"3.5 \, \mathrm{m}"),
                         (7, "series1", r"7 \, \mathrm{m}")):
        left.function(lambda t: u(x, t), 0, 2, n=300, color=col, width=1.0)
    left.label((1, 1), r"0 \, \mathrm{m}", pos="above", size="scriptsize", color="series2", gap=2.5)
    left.label((1.18, u(3.5, 1.18)), r"3.5 \, \mathrm{m}", pos="above right", size="scriptsize", gap=2.5)
    left.label((1.44, u(7, 1.44)), r"7 \, \mathrm{m}", pos="above right", size="scriptsize", color="series1", gap=2.5)
    left.caption = "over two years"
    right.view(-1.25, 1.25, -15.5, 1.8)
    right.path([(-1.1, 0), (1.25, 0)], color="ink", width=0.5, arrow="->")
    right.path([(0, 1), (0, -15.5)], color="ink", width=0.5, arrow="->")
    right.label((1.25, 0), "u", pos="above left", size="footnotesize", gap=3)
    right.label((0, -15.5), "x", pos="right", size="footnotesize", gap=3)
    for d in ("3.5", "7", "10.5"):
        right.path([(-1.05, -float(d)), (1.05, -float(d))], color="light", width=0.4)
        right.label((1.05, -float(d)), d, pos="right", size="scriptsize", gap=3)
    for s in (-1, 1):
        right.path([(s * math.exp(-B * d / 10), -d / 10) for d in range(0, 146)], color="muted", width=0.6, dash="dashed")
        right.tick((s, 0), (0, 1))
        right.label((s, 0), str(s), pos="above", size="scriptsize", gap=3)
    for t, col in ((0, "series2"), (0.25, "ink"), (0.5, "series1"), (0.75, "series3")):
        right.path([(u(d / 10, t), -d / 10) for d in range(0, 146)], color=col, width=1.0)
    right.caption = "four times of the year"
