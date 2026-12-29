"""D15, Chapter 2, fig:bins-loads. 1000 balls go into 1000 bins, once with one choice and once with two choices,
with the generator random.Random(2026) of Python. For each load k the bars give the number of bins with load k.

The program checks that the bars of each rule add up to 1000 bins and to 1000 balls, and the largest loads of the
two runs, 5 with one choice and 3 with two choices. With two choices most bins have load 1, and fewer bins are empty.
"""

import random

from mhb.figlib import figure, style

N = 1000


def throw(n, m, d, rng):
    loads = [0] * n
    for _ in range(m):
        best = rng.randrange(n)
        for _ in range(d - 1):
            c = rng.randrange(n)
            if loads[c] < loads[best]:
                best = c
        loads[best] += 1
    return loads


def counts(loads):
    c = [0] * (max(loads) + 1)
    for x in loads:
        c[x] += 1
    return c


RNG = random.Random(2026)
ONE = counts(throw(N, N, 1, RNG))
TWO = counts(throw(N, N, 2, RNG))
for c in (ONE, TWO):
    assert sum(c) == N and sum(k * x for k, x in enumerate(c)) == N
assert len(ONE) - 1 == 5 and len(TWO) - 1 == 3
assert TWO[1] > 500 and TWO[0] < ONE[0]
K = len(ONE)

ALT = ("A bar chart of the number of bins against the load, from 0 to 5, with two bars at each load. The bars of "
       "one choice fall from about 370 bins at loads 0 and 1 to 14 bins at load 4 and 3 bins at load 5. The "
       "bars of two choices are about 240 at load 0, above 500 at load 1, about 220 at load 2, and 10 at load "
       "3, with none above 3.")


@figure("d15-bins-loads", size=(4.4, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.6, K - 0.4, 0, 600, xlabel=r"\text{load}", ylabel="", xticks=list(range(K)), yticks=[200, 400, 600],
           origin=(-0.6, 0), over=0.2, zero="")
    w = 0.36
    for k in range(K):
        for x0, v, col in [(k - w, ONE[k], "series1"), (k, TWO[k] if k < len(TWO) else 0, "series2")]:
            if v:
                box = [(x0, 0), (x0 + w, 0), (x0 + w, v), (x0, v)]
                c.region(box, color=col, k=0.55)
                c.polygon(box, color="ink", width=style.CTRL)
    for j, (name, col) in enumerate([("one choice", "series1"), ("two choices", "series2")]):
        y = 560 - 70 * j
        box = [(3.6, y - 20), (3.9, y - 20), (3.9, y + 20), (3.6, y + 20)]
        c.region(box, color=col, k=0.55)
        c.polygon(box, color="ink", width=style.CTRL)
        c.text((4.0, y), name, pos="right", size="footnotesize")
