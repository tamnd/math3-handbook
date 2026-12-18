"""P3, Chapter 4, fig:slaw-opening. Twenty paths of a random series with the terms +-1/k, and twenty with +-1/sqrt(k).

For the seeds 1 to 20 of Python's random, one sequence of fair signs eps_k, k <= 10^5, and its two partial sums
sum_{k<=n} eps_k / k (panel a) and sum_{k<=n} eps_k / sqrt(k) (panel b), against log10 n on a grid of 201 points.
The program checks that each path of (a) moves by less than 0.05 after n = 10^4, that the final values of (a) spread
over an interval of width between 3 and 7, and that at least five paths of (b) move by more than 1 after n = 10^4.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 10 ** 5
GRID = sorted({int(round(10 ** (e / 40))) for e in range(201)})
A, B = [], []
for seed in range(1, 21):
    rng = random.Random(seed)
    s = t = 0.0
    pa, pb, gi = [], [], 0
    for k in range(1, N + 1):
        e = 1.0 if rng.random() < 0.5 else -1.0
        s += e / k
        t += e / math.sqrt(k)
        if k == GRID[gi]:
            pa.append((math.log10(k), s))
            pb.append((math.log10(k), t))
            gi += 1
    A.append(pa)
    B.append(pb)
I4 = GRID.index(10 ** 4)
assert all(abs(p[-1][1] - p[I4][1]) < 0.05 for p in A)
FIN = [p[-1][1] for p in A]
WIDTH = max(FIN) - min(FIN)
assert 3 < WIDTH < 7
assert sum(abs(p[-1][1] - p[I4][1]) > 1 for p in B) >= 5
YA = math.ceil(max(abs(y) for p in A for _, y in p))
YB = math.ceil(max(abs(y) for p in B for _, y in p))

ALT = ("Two panels against log10 n from 0 to 5. (a) Twenty curves of the series with terms plus or minus 1/k: they "
       f"move at first and then flatten, ending spread over about {WIDTH:.1f} units. (b) Twenty curves of the series "
       "with terms plus or minus 1/sqrt(k): they fan out and keep moving up to the right edge.")


@figure("p3-slaw-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 5.2, -YA, YA, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-YA, 0, YA],
           origin=(0, -YA), over=0.45)
    for p in A:
        a.curve(p, color="series1", width=0.45)
    a.caption = r"$\sum_{k \le n} \varepsilon_k / k$"
    b.axes(0, 5.2, -YB, YB, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-YB, 0, YB],
           origin=(0, -YB), over=0.45)
    for p in B:
        b.curve(p, color="series2", width=0.45)
    b.caption = r"$\sum_{k \le n} \varepsilon_k / \sqrt{k}$"
