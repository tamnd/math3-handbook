"""D1, Chapter 16, fig:timing-plot. Measured times of insertion sort and merge sort on random lists.

The data are the times that TestTiming in examples/D1/sorting printed on our server (an AMD EPYC machine, shared with
other jobs): for each n = 1000, 2000, ..., 128000 the smallest time of five runs on one list of random integers. Both
axes are logarithmic. The grey lines are c n^2 and c' n log2 n, each fitted to the largest measurement. The method: the
program fits the least squares slopes of ln t against ln n, as FitExponent does, and checks that they round to 2.09
and 0.98.
"""

import math

from mhb.figlib import FULL, figure, style

N = [1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000]
INSERTION = [0.000167, 0.000557, 0.002582, 0.009797, 0.045847, 0.193071, 0.853988, 3.889316]
MERGE = [0.000415, 0.000947, 0.001735, 0.001798, 0.004299, 0.010972, 0.021058, 0.061939]


def slope(ns, ts):
    xs = [math.log(n) for n in ns]
    ys = [math.log(t) for t in ts]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


assert round(slope(N, INSERTION), 2) == 2.09 and round(slope(N, MERGE), 2) == 0.98

C2 = INSERTION[-1] / N[-1] ** 2
C1 = MERGE[-1] / (N[-1] * math.log2(N[-1]))

ALT = ("A plot with logarithmic scales on both axes: the length n from 1000 to 128000 across, the time in seconds "
       "from 0.0001 to 10 upward. Squares for insertion sort rise along a steep grey line to almost 4 seconds. Dots "
       "for merge sort rise along a flat grey line to about 0.06 seconds. At n = 1000 merge sort is a little slower.")


def P(n, t):
    return (math.log10(n), math.log10(t))


@figure("d1-timing-plot", size=(FULL * 0.9, 2.4), aspect="auto", alt=ALT)
def timing(c):
    c.axes(2.9, 5.35, -4.2, 1.0, xlabel="n", ylabel="t", xticks=[3, 4, 5],
           xticklabels=["10^3", "10^4", "10^5"], yticks=[-4, -3, -2, -1, 0, 1],
           yticklabels=["10^{-4}", "10^{-3}", "0.01", "0.1", "1", "10"], origin=(2.9, -4.2), zero="", grid=True)
    ns = [10 ** (2.95 + 0.02 * k) for k in range(121)]
    c.curve([P(n, C2 * n * n) for n in ns if C2 * n * n < 10 ** 1.0], color="muted", width=style.CTRL)
    c.curve([P(n, C1 * n * math.log2(n)) for n in ns], color="muted", width=style.CTRL)
    for n, t in zip(N, INSERTION):
        x, y = P(n, t)
        h, v = 0.022, 0.095
        c.polygon([(x - h, y - v), (x + h, y - v), (x + h, y + v), (x - h, y + v)], color="accent",
                  width=style.CTRL, fill="accent")
    for n, t in zip(N, MERGE):
        c.point(P(n, t), color="ink", r=1.8)
    c.label(P(N[-1], INSERTION[-1]), r"\text{insertion sort}", pos="left", size="footnotesize", color="accent", gap=6)
    c.label(P(N[-1], MERGE[-1]), r"\text{merge sort}", pos="below left", size="footnotesize", gap=4)
    c.label(P(10 ** 4.3, C2 * 10 ** 8.6), "c n^2", pos="above left", size="footnotesize", color="muted")
    c.label(P(10 ** 4.3, C1 * 10 ** 4.3 * math.log2(10 ** 4.3)), r"c' n \log_2 n", pos="above left",
            size="footnotesize", color="muted")
