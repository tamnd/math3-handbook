"""T8, Chapter 5, fig:dgsc-sizes. The two bounds for log|rho|/r against log r, for d = 2 and C_4 = C_6 = 10.

Lower bound -log 10 - (d - 1) log r. Upper bound log 10 - (d - 1/2) log r. The program works with decimal logarithms and checks
that they are equal at r = (C_4 C_6)^2 = 10^4.
"""

from mhb.figlib import figure, tint

D = 2


def low(x):
    return -1 - (D - 1) * x


def high(x):
    return 1 - (D - 0.5) * x


assert low(4) == high(4) == -5 and high(3) > low(3) and high(5) < low(5)

ALT = ("Two falling lines against the base 10 logarithm of r, from 0 to 7. The upper bound starts at 1 and falls faster, with "
       "the slope -3/2. The lower bound starts at -1 with the slope -1. They cross at 4, where r is 10^4. The wedge between "
       "them to the left of 4 is filled.")


@figure("t8-dgsc-sizes", size=(4.7, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.75, 8.6, -10.6, 2.6)
    c.polygon([(0, 1), (4, -5), (0, -1)], fill=tint("series1", 0.8), color=tint("series1", 0.8), width=0)
    c.axes(0, 7.6, -10, 1.8, xlabel=r"\log_{10}r", ylabel=r"\tfrac1r\log_{10}\lvert\rho\rvert", xticks=[2, 6],
           yticks=[-5], over=0.1, zero="")
    c.segment((4, 0), (4, -5), color="muted", width=0.5, dash="dashed")
    c.segment((0, high(0)), (7, high(7)), color="series1", width=1)
    c.segment((0, low(0)), (7, low(7)), color="series2", width=1)
    c.point((4, -5), color="ink", r=2.2)
    c.label((4, 0), "4", pos="above", size="footnotesize")
    c.text((5.5, -5.8), "lower bound", pos="right", color="series2", size="footnotesize")
    c.text((6.2, high(6.2)), "upper bound", pos="below left", color="series1", size="footnotesize")
