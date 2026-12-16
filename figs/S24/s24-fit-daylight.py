"""S24, Chapter 11, fig:fit-daylight (04-fit-laws.md).

A sine model for the hours of daylight in London over a year: D(t) = 12.2 + 4.4 sin(2 pi (t - 80) / 365), with t the
day of the year. The midline 12.2 is the mean of the longest day, about 16.6 hours, and the shortest, about 7.8
hours; the amplitude 4.4 is half their difference; the period is 365 days; the wave crosses the midline upwards
at the spring equinox, day 80.
"""
import math

from mhb.figlib import WIDE, figure


def D(t):
    return 12.2 + 4.4 * math.sin(2 * math.pi * (t - 80) / 365)


assert abs(D(80) - 12.2) < 1e-12 and abs(D(80 + 365 / 4) - 16.6) < 1e-9 and abs(D(80 - 365 / 4) - 7.8) < 1e-9

ALT = ("Axes with the day t from 0 to 365 across and the hours D from 0 to 18 up. A sine wave starts near 8 hours in "
       "January, crosses the dashed midline at 12.2 on day 80, peaks at 16.6 near day 171, crosses again near day 263 "
       "and falls to 7.8 near day 354. Dashed lines mark the levels 16.6 and 7.8.")


@figure("s24-fit-daylight", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def daylight(c):
    c.axes(0, 375, 0, 17.6, xlabel="t", ylabel="D", xticks=[80, 171, 263, 365], yticks=[7.8, 12.2, 16.6],
           over=0.6)
    for lev in (7.8, 12.2, 16.6):
        c.segment((0, lev), (370, lev), color="muted", dash="dashed")
    c.curve([(t, D(t)) for t in range(0, 366, 3)], width=1.0)
    c.point((80, 12.2), r=1.7)
    c.point((80 + 365 / 4, 16.6), r=1.7)
