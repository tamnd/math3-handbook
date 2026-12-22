"""T3, Chapter 7, fig:anxf-argument. The function S(T) = N(T) - 1 - theta(T)/pi for 0 < T <= 200.

The program checks S(T) at 50, 100 and 200."""

import math

import numpy as np

from _anxf import heights
from _anzf import log_gamma
from mhb.figlib import FULL, figure

G = heights(200)


def smooth(t):
    t = np.asarray(t, float)
    return 1 + (log_gamma(0.25 + 0.5j * t).imag - t / 2 * math.log(math.pi)) / math.pi


S = lambda T: float((G <= T).sum() - smooth(T)[0])        # noqa: E731
assert all(abs(S(T) - v) < 6e-5 for T, v in ((50, 0.5771), (100, -0.0024), (200, -0.1933)))
ENDS = [0.01, *G, 200]
LINE = []
for k in range(len(ENDS) - 1):
    t = np.linspace(ENDS[k], ENDS[k + 1], 60 if k == 0 else 8)
    LINE += list(zip(t, k - smooth(t)))
TOP, LOW = max(y for _, y in LINE), min(y for _, y in LINE)
print(TOP, LOW)
assert TOP < 1 and LOW > -1.01
ALT = ("A saw over T from 0 to 200. After a smooth start it jumps up by 1 at each of 79 places and falls between them. All values lie "
       "between minus 1 and 1, and the teeth become closer to the right.")


@figure("t3-anxf-argument", size=(FULL, 2.2), aspect="auto", alt=ALT)
def argument(c):
    c.axes(0, 206, -1.1, 1.1, xlabel="", ylabel="S(T)", xticks=[50, 100, 150, 200], yticks=[-1, -0.5, 0.5, 1], over=0.2, zero="",
           bare=("x50", "x100", "x150", "x200"))
    c.label((206.2, 0), "T", pos="right")
    for x in (50, 100, 150, 200):
        c.label((x, -1.1), str(x), pos="below", size="footnotesize")
    c.curve(LINE, color="series1", width=0.8)
