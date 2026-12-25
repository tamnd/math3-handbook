"""N9, Chapter 8, fig:pne-string. Kinetic and potential energy of the plucked string of ex:pne-plucked.

The string has the ends 0 and 1 and is pulled at x = 1/4 to the height 1, so g has the slopes 4 and -4/3. Its sine
coefficients are 32 sin(k pi/4)/(3 k^2 pi^2). The program adds the energies of 4000 modes, and checks the sum 8/3 and
the exact kinetic energy: 64 t/9 up to t = 1/4, then 16/9 up to t = 3/4, then down to 0 at t = 1.
"""

import math

from mhb.figlib import WIDE, figure

TERMS = 4000
WEIGHT = [(32 * math.sin(k * math.pi / 4) / (3 * k * math.pi)) ** 2 / 4 for k in range(1, TERMS + 1)]
TOTAL = sum(WEIGHT)


def kinetic(t):
    return sum(w * math.sin(k * math.pi * t) ** 2 for k, w in enumerate(WEIGHT, 1))


def exact(t):
    t = t % 1
    return 64 / 9 * min(t, 0.25, 1 - t)


POINTS = [(j / 160, kinetic(j / 160)) for j in range(321)]
assert abs(TOTAL - 8 / 3) < 1e-3
assert all(abs(k - exact(t)) < 1e-3 for t, k in POINTS)
assert abs(sum(k for _, k in POINTS[:160]) / 160 - 4 / 3) < 1e-3

ALT = ("Three graphs over the time from 0 to 2. The sum is a horizontal line at 8/3. The kinetic energy starts at 0, "
       "rises in a straight line to 16/9 at t = 1/4, is constant until t = 3/4 and falls to 0 at t = 1; then the same "
       "again. The potential energy is its mirror image: 8/3 at the start and 8/9 on the flat parts.")


@figure("n9-pne-string", size=(WIDE * 0.95, 2.3), aspect="auto", alt=ALT)
def string(c):
    c.axes(0, 2, 0, 2.9, xlabel="t", ylabel="", xticks=[0.25, 0.75, 1, 2], yticks=[8 / 9, 16 / 9, 8 / 3],
           xticklabels=[r"\frac14", r"\frac34", "1", "2"], yticklabels=[r"\frac89", r"\frac{16}{9}", r"\frac83"],
           over=0.09)
    c.path([(0, TOTAL), (2, TOTAL)], color="ink", width=0.8)
    c.path(POINTS, color="series2", width=1.2)
    c.path([(t, TOTAL - k) for t, k in POINTS], color="series1", width=1.2)
    c.label((0.5, 16 / 9), "kinetic", pos="above", size="footnotesize", color="series2", gap=3, math=False)
    c.label((0.5, 8 / 9), "potential", pos="below", size="footnotesize", color="series1", gap=3, math=False)
    c.label((1.5, 8 / 3), "sum", pos="below", size="footnotesize", gap=3, math=False)
