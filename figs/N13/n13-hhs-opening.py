"""N13, Chapter 8, fig:hhs-opening. The transforms of 1_[0, 1] and of 1_[0, 1] - 1_[3, 4].

Both are logarithms in closed form. The program checks the two tails: x |Hf| tends to 1/pi and x^2 |Hf_3| tends to 3/pi.
"""

import math

from mhb.figlib import FULL, figure


def one(x):
    return math.log(abs(x / (x - 1))) / math.pi


def two(x):
    return one(x) - one(x - 3)


assert abs(1e4 * one(1e4) * math.pi - 1) < 1e-3 and abs(1e8 * abs(two(1e4)) * math.pi / 3 - 1) < 1e-3

ALT = ("Left: two curves. The dashed one goes to minus infinity at 0 and to plus infinity at 1; the solid one does "
       "the same and also goes to plus infinity at 3 and to minus infinity at 4. Right: on logarithmic scales two "
       "curves that become straight lines. The lower one falls twice as fast.")
TOP = 1.05


def pieces(f, breaks):
    out = []
    for a, b in zip(breaks, breaks[1:]):
        xs = [a + (b - a) * (1 - math.cos(math.pi * (i + 0.5) / 160)) / 2 for i in range(160)]
        out.append([(x, f(x)) for x in xs if abs(f(x)) <= TOP])
    return out


@figure("n13-hhs-opening", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1.15, 1), alt=ALT)
def opening(left, right):
    left.axes(-3, 7.6, -TOP, TOP, xlabel="x", ylabel="", xticks=[1, 3, 4], yticks=[-1, 1], origin=(0, 0), zero="", over=0.3)
    for pts in pieces(one, [-3, 0, 1, 7]):
        left.path(pts, color="ink", width=1.0, dash="dashed")
    for pts in pieces(two, [-3, 0, 1, 3, 4, 7]):
        left.path(pts, color="accent", width=1.3)
    left.label((6.3, one(6.3)), "Hf", pos="above", size="scriptsize", gap=3)
    left.label((5.6, two(5.6)), "Hf_3", pos="below", size="scriptsize", gap=3)
    right.axes(1, 3, -6.2, -1, xlabel="x", ylabel="", xticks=[1, 2, 3], xticklabels=["10", "10^2", "10^3"], yticks=[-6, -5, -4, -3, -2],
               yticklabels=["10^{-6}", "10^{-5}", "10^{-4}", "10^{-3}", "10^{-2}"], origin=(1, -6.2), zero="", over=0.1)
    us = [1 + i / 50 for i in range(101)]
    for f, c, p, color, dash, tex in ((one, 1, 1, "ink", "dashed", "|Hf|"), (two, 3, 2, "accent", "solid", "|Hf_3|")):
        right.path([(u, math.log10(c / math.pi) - p * u) for u in (1, 3)], color="muted", width=0.7)
        right.path([(u, math.log10(abs(f(10 ** u)))) for u in us], color=color, width=1.2, dash=dash)
        right.label((2, math.log10(abs(f(100)))), tex, pos="above right", size="scriptsize", gap=3)
    left.caption = "the two transforms"
    right.caption = "their tails"
