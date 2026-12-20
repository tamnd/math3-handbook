"""P3, Chapter 13, fig:brown-schauder. The Schauder functions of the first levels.

No random numbers. Panel (a) draws s_0(t) = t and the tent s_{1,1} of height 2^-1 at t = 1/2. Panel (b) draws the
tents s_{2,1} and s_{2,3} of height 2^-(3/2). Panel (c) draws the four tents of level 3, of height 2^-2. The program
checks that the sum of s(1/4) s(3/4) over all Schauder functions up to level 14 is within 10^-3 of min(1/4, 3/4) = 1/4,
and the same for (s, t) = (0.3, 0.7).
"""

import numpy as np

from mhb.figlib import FULL, figure


def tent(n, k, t):
    h = 2.0 ** -n
    return 2.0 ** (-(n + 1) / 2) * np.maximum(0.0, 1 - np.abs(t - k * h) / h)


def kernel(s, t, top=14):
    tot = s * t
    for n in range(1, top + 1):
        for k in range(1, 2 ** n, 2):
            tot += tent(n, k, s) * tent(n, k, t)
    return float(tot)


assert abs(kernel(0.25, 0.75) - 0.25) < 1e-3
assert abs(kernel(0.3, 0.7) - 0.3) < 1e-3

ALT = ("Three panels on the unit interval. (a) The straight line from the origin to the point (1, 1) and a tent with "
       "its peak of height one half at one half. (b) Two lower tents with peaks at one quarter and three quarters. "
       "(c) Four still lower tents with peaks at the odd eighths.")


@figure("p3-brown-schauder", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def schauder(a, b, c):
    for pan in (a, b, c):
        pan.axes(0, 1, 0, 1, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    a.curve([(0, 0), (1, 1)], color="series1", width=0.9)
    a.label((0.85, 0.85), r"s_0", pos="left", color="series1", size="footnotesize")
    a.curve([(0, 0), (0.5, 0.5), (1, 0)], color="series2", width=0.9)
    a.label((0.5, 0.5), r"s_{1,1}", pos="above left", color="series2", size="footnotesize")
    a.caption = r"levels 0 and 1"
    h2 = 2.0 ** -1.5
    for k in (1, 3):
        b.curve([((k - 1) / 4, 0), (k / 4, h2), ((k + 1) / 4, 0)], color="series3", width=0.9)
        b.label((k / 4, h2), rf"s_{{2,{k}}}", pos="above", color="series3", size="footnotesize")
    b.caption = r"level 2"
    for k in (1, 3, 5, 7):
        c.curve([((k - 1) / 8, 0), (k / 8, 0.25), ((k + 1) / 8, 0)], color="series4", width=0.9)
    c.caption = r"level 3"
