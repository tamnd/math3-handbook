"""S18, Chapter 5, fig:cmpd-question (05-cmpd-depreciation.md).

Points (n, (1 + 1/n)^n) for n = 1..40, under a dashed line at 2.72. The height is 10(v - 1.9).
"""
from mhb.figlib import FULL, figure


def f(n):
    return (1 + 1 / n) ** n


def h(v):
    return 10 * (v - 1.9)


assert f(1) == 2 and f(2) == 2.25 and round(f(40), 4) == 2.6851
assert all(f(n) < f(n + 1) < 2.72 for n in range(1, 40))


@figure("s18-cmpd-question", size=(FULL * 0.85, 2.6), alt="Forty points for n from 1 to 40. They start at 2 and 2.25, rise fast at first and then more and more slowly, and reach about 2.685 at n = 40. All of them lie below a dashed line at 2.72.")
def question(c):
    c.axes(0, 41, 0, 8.8, xlabel="n", ylabel="", xticks=[1, 10, 20, 30, 40], yticks=[1, 3, 5, 7],
           yticklabels=["2.0", "2.2", "2.4", "2.6"], zero="")
    c.points([(n, h(f(n))) for n in range(1, 41)], color="series1")
    c.segment((0, h(2.72)), (41, h(2.72)), color="series2", dash="dashed")
    c.label((41, h(2.72)), "2.72", pos="right", size="footnotesize", color="series2")
