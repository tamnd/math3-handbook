"""S24, Chapter 11, fig:fit-cooling (02-fit-ratios.md).

A cup of coffee cools in a room at 20 degrees: the temperatures T at t = 0, 5, ..., 30 minutes are 90.0, 79.6, 70.4,
63.1, 56.4, 51.2 and 46.5. (a) The points fall along a curve towards the dashed level 20. (b) A semi-log plot: the
points (t, log(T - 20)) lie close to a line (series 1), while the points (t, log T) bend (series 2).
"""
import math

from mhb.figlib import WIDE, figure

TS = [0, 5, 10, 15, 20, 25, 30]
TEMP = [90.0, 79.6, 70.4, 63.1, 56.4, 51.2, 46.5]
EX = [math.log10(T - 20) for T in TEMP]
LT = [math.log10(T) for T in TEMP]
M = (EX[-1] - EX[0]) / 30
assert abs(M + 0.01406) < 0.0001 and abs(10 ** M - 0.968) < 0.001
assert all(abs(EX[k] - (EX[0] + M * TS[k])) < 0.006 for k in range(7))
# the ratios of T drift upwards, the ratios of T - 20 do not
assert TEMP[1] / TEMP[0] < TEMP[-1] / TEMP[-2] - 0.02

ALT = ("Two panels. Left: the temperature T against the time t from 0 to 30 minutes, seven dots falling from 90 to 46.5 "
       "along a curve that flattens, above a dashed horizontal line at 20. Right: the logarithms. The dots of "
       "log of T minus 20 fall from 1.85 to 1.42 along a straight line. The dots of log T fall from 1.95 to 1.67 and "
       "bend.")


@figure("s24-fit-cooling", size=(WIDE, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def cooling(a, b):
    a.axes(0, 33, 0, 95, xlabel="t", ylabel="T", xticks=[10, 20, 30], yticks=[20, 50, 90], over=1.5)
    a.segment((0, 20), (33, 20), color="muted", dash="dashed")
    a.curve([(t / 2, 20 + 70 * 10 ** (M * t / 2)) for t in range(0, 67)], color="series1", width=0.8)
    for t, T in zip(TS, TEMP):
        a.point((t, T), color="series1", r=1.9)
    a.caption = "temperature"
    b.axes(0, 33, 1.3, 2.02, xlabel="t", ylabel="", xticks=[10, 20, 30], yticks=[1.4, 1.6, 1.8, 2.0], over=0.04,
           origin=(0, 1.3), zero="")
    b.curve([(0, EX[0]), (32, EX[0] + 32 * M)], color="series1", width=0.8)
    b.path(list(zip(TS, LT)), color="series2", width=0.5, dash="dashed")
    for t, e, l in zip(TS, EX, LT):
        b.point((t, e), color="series1", r=1.9)
        b.point((t, l), color="series2", r=1.9)
    b.label((15, EX[3]), "\\log(T - 20)", pos="below left", size="footnotesize", color="series1")
    b.label((15, LT[3]), "\\log T", pos="above right", size="footnotesize", color="series2")
    b.caption = "semi-log plot"
