"""S22, Chapter 9, fig:cfi-opening (index.md).

Five invented polls of the voters of one town on the same question, each with its sample size n, its sample
proportion and its 95% interval p-hat +- 1.96 sqrt(p-hat (1 - p-hat) / n). The polls disagree on p-hat, but their
intervals overlap, and the smaller polls have the longer intervals.
"""
import math

from mhb.figlib import FULL, figure

POLLS = [(400, 0.55), (600, 0.49), (800, 0.50), (1000, 0.52), (1500, 0.51)]   # invented: (n, p-hat)


def margin(n, ph):
    return 1.96 * math.sqrt(ph * (1 - ph) / n)


M = [round(margin(n, ph), 3) for n, ph in POLLS]
assert M == [0.049, 0.04, 0.035, 0.031, 0.025]
LO = max(ph - margin(n, ph) for n, ph in POLLS)
HI = min(ph + margin(n, ph) for n, ph in POLLS)
assert round(LO, 3) == 0.501 and round(HI, 3) == 0.53      # all five intervals share [0.501, 0.530]


@figure("s22-cfi-opening", size=(FULL, 1.9), aspect="auto", alt="Five horizontal intervals, one for each poll, on a scale from 0.40 to 0.62. From the top: n = 400 with the estimate 0.55 and an interval from 0.50 to 0.60; n = 600 with 0.49, from 0.45 to 0.53; n = 800 with 0.50, from 0.47 to 0.53; n = 1000 with 0.52, from 0.49 to 0.55; n = 1500 with 0.51, from 0.48 to 0.54. A shaded band from 0.501 to 0.530 crosses all five intervals.")
def opening(c):
    c.axes(0.40, 0.62, 0, 6, xticks=[0.40, 0.45, 0.50, 0.55, 0.60], yticks=(), xlabel=r"p", ylabel="",
           origin=(0.40, 0), zero="", over=0.01)
    c.polygon([(LO, 0), (HI, 0), (HI, 5.6), (LO, 5.6)], fill="light", color=None)
    for i, (n, ph) in enumerate(POLLS):
        y = 5 - i
        m = margin(n, ph)
        c.segment((ph - m, y), (ph + m, y), color="accent", width=1.6)
        c.segment((ph - m, y - 0.18), (ph - m, y + 0.18), color="accent", width=1.0)
        c.segment((ph + m, y - 0.18), (ph + m, y + 0.18), color="accent", width=1.0)
        c.point((ph, y), color="ink", r=2.0)
        c.text((0.405, y), f"n = {n}", pos="right", size="footnotesize")
