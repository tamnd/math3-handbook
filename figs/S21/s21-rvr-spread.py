"""S21, Chapter 11, fig:rvr-spread (05-rvr-spread.md).

Three games with the expected win 2: A pays 2 always; B pays 0 or 4 with probability 1/2 each; C pays 20 with
probability 1/10, else 0. Their standard deviations are 0, 2 and 6.
"""
from math import isclose, sqrt

from mhb.figlib import FULL, figure, tint

GAMES = {"A": {2: 1.0}, "B": {0: 0.5, 4: 0.5}, "C": {0: 0.9, 20: 0.1}}


def mean(d):
    return sum(x * p for x, p in d.items())


def sd(d):
    m = mean(d)
    return sqrt(sum((x - m) ** 2 * p for x, p in d.items()))


assert all(isclose(mean(d), 2) for d in GAMES.values())
assert [round(sd(d), 9) for d in GAMES.values()] == [0, 2, 6]
XMAX = 21
H = 2.0  # height of probability 1


@figure("s21-rvr-spread", size=(FULL, 1.9), panels=3, ratios=(1, 1, 1), share=False, aspect="auto", alt="Three bar charts side by side, each with the wins from 0 to 20 on the horizontal axis and a dashed line at the mean 2. Game A: one bar of height 1 at 2, standard deviation 0. Game B: two bars of height one half at 0 and 4, standard deviation 2. Game C: a bar of height 0.9 at 0 and a bar of height 0.1 at 20, standard deviation 6.")
def spread(a, b, c):
    for cv, (name, d) in zip((a, b, c), GAMES.items()):
        cv.axes(-1, XMAX, 0, H, xlabel="", ylabel="", xticks=[0, 10, 20], yticks=[], origin=(-1, 0), zero="")
        for x, p in d.items():
            cv.polygon([(x - 0.6, 0), (x + 0.6, 0), (x + 0.6, p * H), (x - 0.6, p * H)], fill=tint("accent", 0.6),
                       color="accent")
            cv.label((x, p * H), f"{p:g}", pos="above", size="footnotesize", halo=True)
        cv.segment((2, 0), (2, H * 0.95), color="muted", dash="dashed")
        cv.text((XMAX / 2, H * 1.3), f"game {name}, $\\sigma = {sd(d):g}$", pos="center", size="small")
