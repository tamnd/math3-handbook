"""T8, Chapter 8, fig:drot-counting. The share of the points of {0, ..., 10}^m with sum at most 4m, m = 1, ..., 40.

The program counts the points exactly by adding one coordinate at a time, and checks the two bounds of the text.
"""

from math import exp, log10

from mhb.figlib import figure

ways, SHARE, COUNT = [1], {}, {}
for m in range(1, 41):
    new = [0] * (len(ways) + 10)
    for s, w in enumerate(ways):
        for i in range(11):
            new[s + i] += w
    ways = new
    COUNT[m] = sum(ways[: 4 * m + 1])
    SHARE[m] = COUNT[m] / 11**m
assert [COUNT[m] for m in (2, 4, 8)] == [45, 4341, 43792749]
assert round(SHARE[40], 3) == 0.024 and round(exp(-40 / 50), 3) == 0.449
assert all(SHARE[m] <= exp(-m / 50) and SHARE[m] <= 10 / m for m in SHARE)
assert [m for m in range(1, 400) if 10 / m < exp(-m / 50)] == list(range(13, 128))

ALT = ("A plot over m from 1 to 40 with a logarithmic vertical axis from 0.01 to 1. The points are the shares. They fall from 0.45 "
       "at m = 1 to 0.024 at m = 40. The solid curve exp(-m/50) falls slowly to 0.45. The dashed curve 10/m starts at 1 for m = 10 and "
       "falls to 0.25. All points are below both curves.")


@figure("t8-drot-counting", size=(4.7, 2.8), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.4, 48.5, -2.22, 0.22)
    c.axes(0, 42, -2, 0.1, xlabel="m", ylabel="", xticks=[10, 20, 30, 40], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"],
           origin=(0, -2), zero="", over=0.5)
    c.path([(0.25 * k, log10(exp(-0.25 * k / 50))) for k in range(161)], color="series2", width=1.0)
    c.path([(0.25 * k, log10(10 / (0.25 * k))) for k in range(40, 161)], color="muted", width=1.0, dash="dashed")
    for m, s in SHARE.items():
        c.point((m, log10(s)), color="series1", r=1.3)
    c.label((40.4, log10(exp(-0.8))), "e^{-m/50}", pos="right", color="series2", size="footnotesize")
    c.label((40.4, log10(0.25)), "10/m", pos="right", color="muted", size="footnotesize")
    c.text((25, -1.72), "share", size="footnotesize", color="series1")
