"""D4, Chapter 10, fig:dsc-iterate. The bound of each round of the proof of thm:dsc-spencer, and their sum.

In the proof for n sets on n points, round j leaves at most t_j n uncolored points with t_j = 0.9^j, and its partial
coloring adds less than 4 sqrt(n) sqrt(g_j) to each set sum, where g_j = 2/e for j = 0, 1, 2 and g_j = t_j ln(2/t_j)
for j >= 3 (the function t ln(2/t) is largest at t = 2/e). Panel (a) shows the terms 4 sqrt(g_j) for j = 0, ..., 60
as bars; panel (b) shows their running sum, with the full sum 4 * 29.8856 = 119.54 of the proof as a dashed line. The
program checks the value of the full sum (to j = 4000), that the terms fall from j = 3 on, and the running sum at j =
60 that the caption gives.
"""

from math import e, log, sqrt

from mhb.figlib import FULL, figure


def g(j):
    t = 0.9 ** j
    return 2 / e if j <= 2 else t * log(2 / t)


TERMS = [4 * sqrt(g(j)) for j in range(4001)]
FULLSUM = sum(TERMS)
RUN = []
acc = 0.0
for j in range(61):
    acc += TERMS[j]
    RUN.append(acc)
assert 119.54 < FULLSUM < 119.55
assert all(TERMS[j + 1] < TERMS[j] for j in range(2, 60))
assert 110.1 < RUN[60] < 110.2, RUN[60]

ALT = ("Two plots against the round j from 0 to 60. (a) Bars that start near 3.4 and fall slowly toward 0. "
       "(b) A rising curve, the running sum of the bars, that bends toward a dashed horizontal line at 119.54 and "
       "reaches about 110 at j = 60.")


@figure("d4-dsc-iterate", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def iterate(a, b):
    a.axes(0, 62, 0, 3.8, xlabel="j", ylabel="", xticks=[0, 20, 40, 60], yticks=[0, 1, 2, 3])
    for j in range(61):
        a.region([(j - 0.35, 0), (j + 0.35, 0), (j + 0.35, TERMS[j]), (j - 0.35, TERMS[j])], color="accent",
                 edge="accent", width=0.4)
    a.caption = r"$4 \sqrt{g_j}$"
    b.axes(0, 62, 0, 130, xlabel="j", ylabel="", xticks=[0, 20, 40, 60], yticks=[0, 40, 80, 120])
    b.segment((0, FULLSUM), (62, FULLSUM), color="muted", dash="dashed", width=0.6)
    b.curve([(j, RUN[j]) for j in range(61)], color="accent")
    b.label((4, FULLSUM), "119.54", pos="below right", size="scriptsize", color="muted")
    b.caption = r"$\sum_{k \le j} 4 \sqrt{g_k}$"
