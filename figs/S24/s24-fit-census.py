"""S24, Chapter 11, fig:fit-census (02-fit-ratios.md).

A semi-log plot of the population P of the United States, in millions, at the censuses 1790 to 1860: the heights are
log P. The eight points lie close to the line through the first and the last, which rises by 0.129 per decade, so
the population grew by the factor 10^0.129 = 1.346 per decade, about 3 per cent a year.
"""
import math

from mhb.figlib import WIDE, figure

YEARS = list(range(1790, 1861, 10))
POP = [3.929, 5.308, 7.240, 9.638, 12.866, 17.069, 23.192, 31.443]
LOGS = [math.log10(p) for p in POP]
M = (LOGS[-1] - LOGS[0]) / 7
assert abs(M - 0.129) < 0.001 and abs(10 ** M - 1.346) < 0.001
assert all(abs(LOGS[k] - (LOGS[0] + M * k)) < 0.015 for k in range(8))  # every point within 0.015 of the line

ALT = ("Axes with the years from 1790 to 1860 across and log P from 0.5 to 1.6 up. Eight dots rise from 0.59 to 1.50 "
       "and lie close to a straight line through the first and the last dot. A step of one decade across and 0.129 "
       "up is marked under the line.")


@figure("s24-fit-census", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def census(c):
    c.axes(1780, 1868, 0.4, 1.6, xlabel="", ylabel="\\log P", xticks=YEARS,
           xticklabels=[str(y) for y in YEARS], yticks=[0.5, 1, 1.5], over=0.06, origin=(1780, 0.4), zero="")
    c.curve([(1785, LOGS[0] - M / 2), (1865, LOGS[-1] + M / 2)], width=0.8)
    for y, l in zip(YEARS, LOGS):
        c.point((y, l), r=1.9)
    x0, y0 = 1820, LOGS[0] + 3 * M
    c.segment((x0, y0), (x0 + 10, y0), color="muted", dash="dashed")
    c.segment((x0 + 10, y0), (x0 + 10, y0 + M), color="muted", dash="dashed")
    c.label((x0 + 5, y0), "10", pos="below", size="footnotesize", color="muted")
    c.label((x0 + 10, y0 + M / 2), "0.129", pos="right", size="footnotesize", color="muted")
