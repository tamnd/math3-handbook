"""T3, Chapter 7, fig:anxf-count. The number N(T) of zeros up to the height T <= 100 and its smooth part.

The program checks N(100) = 29 and the smooth part 29.0023 at T = 100."""

from math import e, log, pi

from _anxf import heights
from mhb.figlib import FULL, figure

G = heights(100)
main = lambda T: T / (2 * pi) * log(T / (2 * pi * e)) + 7 / 8     # noqa: E731
assert len(G) == 29 and abs(main(100) - 29.0023) < 5e-5
assert all(abs(k + d - main(g)) < 1.2 for k, g in enumerate(G) for d in (0, 1))
STEP = [(0, 0)]
for k, g in enumerate(G):
    STEP += [(g, k), (g, k + 1)]
STEP.append((100, 29))
ALT = ("A staircase over T from 0 to 100. It is 0 up to T = 14 and then rises by 1 at each of 29 places, up to the height 29. A dashed "
       "smooth curve runs through the middle of the steps.")


@figure("t3-anxf-count", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def count(c):
    c.axes(0, 100, 0, 30, xlabel="T", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[10, 20, 30], over=1.5)
    c.curve([(T / 4, main(T / 4)) for T in range(40, 401)], color="series2", dash="dashed", width=1.0)
    c.curve(STEP, color="series1", width=1.1)
