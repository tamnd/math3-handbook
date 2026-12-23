"""N16, Chapter 5, fig:uqe-generic. Points of two orbits of the doubling map, sorted into 32 intervals.

The binary digits of the start are independent with the probability 1/2 or 1/4 for the digit 1, from a random number
generator with a fixed seed. The point number n lies in the interval of the word x_n ... x_(n+4). The program asserts
that the heights are close to 1 on the left and to 32 (1/4)^j (3/4)^(5-j) on the right.
"""

import random

from mhb.figlib import FULL, figure, tint

N, L = 10 ** 5, 5


def heights(p, seed):
    r = random.Random(seed)
    d = [int(r.random() < p) for _ in range(N + L - 1)]
    count = [0] * 2 ** L
    for n in range(N):
        count[int("".join(map(str, d[n:n + L])), 2)] += 1
    return [2 ** L * k / N for k in count]


def law(p, i):
    j = bin(i).count("1")
    return 2 ** L * p ** j * (1 - p) ** (L - j)


FAIR, OTHER = heights(0.5, 1), heights(0.25, 2)
assert max(abs(h - 1) for h in FAIR) < 0.08
assert max(abs(h - law(0.25, i)) for i, h in enumerate(OTHER)) < 0.15
assert abs(law(0.25, 0) - 7.59) < 0.01

ALT = ("Two histograms over the interval from 0 to 1 with 32 bars. The bars on the left are all close to the height 1. "
       "On the right the first bar has the height 7.6, and the heights fall in a pattern that repeats on smaller scales.")


@figure("n16-uqe-generic", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def generic(left, right):
    for c, h, top, ticks, p in ((left, FAIR, 1.3, [0.5, 1], 0.5), (right, OTHER, 8.3, [1, 2, 4, 6, 8], 0.25)):
        c.axes(0, 1.07, 0, top, xlabel="", ylabel="", xticks=[0.25, 0.5, 0.75, 1],
               xticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"], yticks=ticks,
               yticklabels=[f"{t:g}" for t in ticks], over=0.0)
        w = 2.0 ** -L
        for i, y in enumerate(h):
            c.polygon([(i * w, 0), ((i + 1) * w, 0), ((i + 1) * w, y), (i * w, y)], fill=tint("accent", 0.65),
                      color="accent", width=0.4)
            c.segment((i * w, law(p, i)), ((i + 1) * w, law(p, i)), color="ink", width=0.7)
