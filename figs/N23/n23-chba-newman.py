"""N23, Chapter 12, fig:chba-newman. The error x - r(x) of Newman's function on (0, 1] for n = 9 and n = 16, over log10 x.

The program computes the error by x - r(x) = 2x R/(1 + R) with R = p(-x)/p(x), and checks the largest errors 0.0105868 (at x = 1) and
0.00147906 (at x = 0.0034).
"""

import math

from mhb.figlib import FULL, figure


def error(n, x):
    R = 1.0
    for k in range(1, n):
        t = math.exp(-k / math.sqrt(n))
        R *= (t - x) / (t + x)
    return 2 * x * R / (1 + R)


US = [-4 + 4 * k / 4000 for k in range(4001)]
BIG = {}
for _n in (9, 16):
    BIG[_n] = max((abs(error(_n, 10 ** u)), 10 ** u) for u in US)
assert abs(BIG[9][0] - 0.0105868) < 1e-7 and BIG[9][1] == 1
assert abs(BIG[16][0] - 0.00147906) < 1e-7 and abs(BIG[16][1] - 0.0034) < 1e-4

ALT = ("Two curves over the logarithm of x from minus 4 to 0, which show the logarithm of the absolute error. Each rises on a straight line from "
       "the left to a first top, then falls deep at equal distances, with lower tops between the falls, and rises again at the "
       "right end. Dots on the level axis mark the places of the falls. Left, n = 9: 8 falls, tops between minus 2.2 and minus 5.2. "
       "Right, n = 16: 15 falls, tops between minus 2.8 and minus 7.9.")
LOW = -9.0


@figure("n23-chba-newman", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def newman(left, right):
    for c, n in ((left, 9), (right, 16)):
        c.axes(-4, 0.05, LOW, -0.5, xlabel="", ylabel="", xticks=[-4, -3, -2, -1, 0], yticks=[-8, -6, -4, -2], over=0.12, zero="",
               origin=(-4, LOW))
        zeros = [-k / math.sqrt(n) / math.log(10) for k in range(n - 1, 0, -1)]
        part = []
        for u in sorted(US + [z + d for z in zeros for d in (-1e-3, -1e-4, -1e-5, 0, 1e-5, 1e-4, 1e-3)]):
            e = abs(error(n, 10 ** u))
            y = math.log10(e) if e > 0 else LOW - 1
            if y > LOW + 0.15 and not any(abs(u - z) < 1e-12 for z in zeros):
                part.append((u, y))
            elif part:
                c.polyline(part, color="series1", width=1.0)
                part = []
        c.polyline(part, color="series1", width=1.0)
        c.points([(z, LOW) for z in zeros], color="series2", r=1.6)
