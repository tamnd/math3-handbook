"""N8, Chapter 9, fig:fagr-random-walk. A random walk on Z/12Z after 1, 5 and 25 steps.

The walk starts at 0. In each step it stays with probability 1/2, and moves by 1 or by -1 with probability 1/4 each. The
bars show the distribution p_n after n steps, from the recursion, and the dashed line is the height 1/12. The program
checks the distribution against the sum (1/12) sum_k cos(pi k/12)^(2n) cos(2 pi k x/12), and the distances
(1/2) sum_x |p_n(x) - 1/12|: 0.7500, 0.4740 and 0.1100.
"""

import math

from mhb.figlib import FULL, figure

N = 12


def walk(n):
    p = [1.0] + [0.0] * (N - 1)
    for _ in range(n):
        p = [p[x] / 2 + (p[x - 1] + p[(x + 1) % N]) / 4 for x in range(N)]
    return p


STEPS = {1: 0.75, 5: 0.4740, 25: 0.1100}
P = {n: walk(n) for n in STEPS}
for n, d in STEPS.items():
    for x in range(N):
        s = sum(math.cos(math.pi * k / N) ** (2 * n) * math.cos(2 * math.pi * k * x / N) for k in range(N)) / N
        assert abs(s - P[n][x]) < 1e-14
    assert abs(sum(abs(v - 1 / N) for v in P[n]) / 2 - d) < 5e-5

ALT = ("Three bar charts over the points 0 to 11, with a dashed line at the height one twelfth. After 1 step the bars "
       "are 0.5 at 0 and 0.25 at 1 and 11. After 5 steps the bars fall from about 0.25 at 0 to nearly 0 at the points 5, 6 "
       "and 7. After 25 steps the bars stay close to the dashed line, a little higher near 0 and lower near 6.")


@figure("n8-fagr-random-walk", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def random_walk(*cs):
    for (n, p), c in zip(P.items(), cs):
        c.axes(-0.6, 11.6, 0, 0.55, xlabel="x", ylabel="", xticks=[0, 3, 6, 9], yticks=[0, 0.25, 0.5], over=0.04, zero="",
               origin=(-0.6, 0), yticklabels=["0", "0.25", "0.5"] if n == 1 else ["", "", ""])
        for x, v in enumerate(p):
            c.region([(x - 0.35, 0), (x + 0.35, 0), (x + 0.35, v), (x - 0.35, v)], color="series1", k=0.45,
                     edge="series1", width=0.5)
        c.segment((-0.6, 1 / N), (11.6, 1 / N), color="series2", width=0.9, dash="dashed")
        c.label((6, 0.5), f"n = {n}", pos="center", size="scriptsize")
