"""C1, Chapter 11, fig:lmm-opening. The errors on [0, 1] for y' = y, y(0) = 1 of the explicit 2-step method
y_{n+2} + 4 y_{n+1} - 5 y_n = h (4 f_{n+1} + 2 f_n), which has order 3, with the steps h = 0.1, 0.05 and 0.025, and
of the Adams-Bashforth method of order 2 with h = 0.025. The starting value y_1 comes from one step of the classical
Runge-Kutta method. The program checks that the error at t = 1 of the order 3 method grows as h shrinks, past 10^18
for h = 0.025, while the error of AB2 stays below 10^-3."""

import math

from _c1 import logaxes
from _lmm import UNSTABLE, ab, run, start
from mhb.figlib import WIDE, figure

f = lambda t, y: y
HS = (0.1, 0.05, 0.025)


def errors(m, h):
    n = round(1 / h)
    ys = run(m, f, 0, start(f, 0, [1.0], h, 2), h, n)
    return [(i * h, abs(ys[i][0] - math.exp(i * h))) for i in range(1, n + 1)]


UN = {h: errors(UNSTABLE, h) for h in HS}
AB2 = errors(ab(2), 0.025)
ENDS = [UN[h][-1][1] for h in HS]
assert ENDS[0] < ENDS[1] < ENDS[2] and ENDS[2] > 1e18, ENDS
assert AB2[-1][1] < 1e-3, AB2[-1]

ALT = ("A plot of the error against t from 0 to 1, with the error on a scale of powers of ten from 10^-8 to 10^20. "
       "Three accent curves for the order 3 method with h = 0.1, 0.05 and 0.025 rise like straight lines, each "
       "steeper than the last: at t = 1 the errors are 2.8, 1.6 x 10^6 and 9 x 10^18. The black curve of AB2 with "
       "h = 0.025 stays flat between 10^-5 and 10^-3.")


@figure("c1-lmm-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 1, -8, 20, xlabel="t", ylabel="\\text{error}", xticks=[0, 0.25, 0.5, 0.75, 1], xlog=False,
            xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=[-8, -4, 0, 4, 8, 12, 16, 20], over=0.05)
    for i, h in enumerate(HS):
        pts = [(t, math.log10(e)) for t, e in UN[h] if e > 1e-8]
        col = f"series{i + 1}"
        c.polyline(pts, color=col, width=1.0)
        c.label(pts[-1], f"h = {h}", pos="right", size="footnotesize", color=col, gap=3)
    pts = [(t, math.log10(e)) for t, e in AB2 if e > 1e-8]
    c.polyline(pts, color="ink", width=1.0)
    c.label(pts[-1], "\\text{AB2}", pos="right", size="footnotesize", gap=3)
