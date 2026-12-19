"""P3, Chapter 8, fig:ldev-tilting. Exponential tilting of a fair die and of a fair coin.

Panel (a) draws the fair die (outlined bars) and its tilt with the masses e^{theta k} / sum_j e^{theta j}, where the
program finds theta by bisection so that the mean is 4; it checks theta = 0.174629. Panel (b) draws the law of the
number S_100 of heads for the fair coin (dots) and for the coin with the head probability 0.6 (circles), which is
the tilt with the mean 60. It checks P(S_100 >= 60) = 0.028 under the first law and 0.543 under the second.
"""

import math

from mhb.figlib import FULL, figure


def tilt(t):
    w = [math.exp(t * k) for k in range(1, 7)]
    s = sum(w)
    return [v / s for v in w]


def mean(q):
    return sum(k * v for k, v in zip(range(1, 7), q))


lo, hi = 0.0, 1.0
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mean(tilt(mid)) < 4 else (lo, mid)
THETA = (lo + hi) / 2
Q = tilt(THETA)
assert abs(THETA - 0.174629) < 1e-6 and abs(mean(Q) - 4) < 1e-12


def binom(n, k, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


N = 100
FAIR = [binom(N, k, 0.5) for k in range(N + 1)]
TILT = [binom(N, k, 0.6) for k in range(N + 1)]
assert abs(sum(FAIR[60:]) - 0.028) < 5e-4 and abs(sum(TILT[60:]) - 0.543) < 5e-4

ALT = ("Two panels. (a) Six outlined bars of equal height 1/6 for the faces 1 to 6, and next to each a shaded bar "
       "of the tilted law, whose heights increase from about 0.10 for the face 1 to about 0.25 for the face 6. (b) "
       "Two bell-shaped rows of points, one centred at 50 and one at 60, with a dashed vertical line at 60.")


@figure("p3-ldev-tilting", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def tilting(a, b):
    a.axes(0.4, 6.8, 0, 0.28, xlabel="k", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.1, 0.2],
           origin=(0.4, 0), over=0.0)
    w = 0.34
    for k in range(1, 7):
        x0 = k - w - 0.02
        a.path([(x0, 0), (x0 + w, 0), (x0 + w, 1 / 6), (x0, 1 / 6)], color="series1", width=0.8, closed=True)
        x1 = k + 0.02
        a.region([(x1, 0), (x1 + w, 0), (x1 + w, Q[k - 1]), (x1, Q[k - 1])], color="series2", edge="series2",
                 width=0.6)
    a.label((1 - w / 2, 1 / 6), r"\frac16", pos="above", size="footnotesize", color="series1")
    a.label((6 + w / 2, Q[5]), r"\theta = 0.1746", pos="left", size="footnotesize", color="series2")
    a.caption = r"the fair die and its tilt"
    b.axes(30, 82, 0, 0.09, xlabel="k", ylabel="", xticks=[40, 50, 60, 70, 80], yticks=[0.04, 0.08],
           origin=(30, 0), over=0.0)
    b.segment((60, 0), (60, 0.088), color="muted", width=0.6, dash="dashed")
    for k in range(30, 81):
        b.point((k, FAIR[k]), color="series1", r=1.1)
        b.point((k, TILT[k]), color="series2", r=1.1, hollow=True)
    b.label((44, 0.075), r"p = \tfrac12", pos="left", size="footnotesize", color="series1")
    b.label((70, 0.07), r"p = 0.6", pos="right", size="footnotesize", color="series2")
    b.caption = r"the law of $S_{100}$"
