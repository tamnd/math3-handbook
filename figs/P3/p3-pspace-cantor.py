"""P3, Chapter 1, fig:pspace-cantor. The Cantor law: its distribution function and 10 000 simulated values.

(a) The Cantor function, built to depth 8 from F(x/3) = F(x)/2 and F((2 + x)/3) = (1 + F(x))/2. (b) A histogram of
10 000 values of sum_{j <= 30} 2 b_j 3^{-j} with fair bits b_j (Python's random with seed 4), in the 81 intervals
of length 1/81. Only the 16 intervals of the fourth stage of the Cantor set get values, each about 1/16 of them, so
the bars have the height about 81/16 = 5.06 as a density. The program checks that the other 65 intervals are empty
and that each of the 16 counts is within five standard errors of 625.
"""

import random

from mhb.figlib import FULL, figure


def cantor_graph(a, b, fa, fb, d):
    if d == 0:
        return [(a, fa), (b, fb)]
    m, t = (fa + fb) / 2, (b - a) / 3
    return cantor_graph(a, a + t, fa, m, d - 1) + cantor_graph(a + 2 * t, b, m, fb, d - 1)


N, K, BINS = 10000, 30, 81
rng = random.Random(4)
counts = [0] * BINS
for _ in range(N):
    x = sum(2 * rng.getrandbits(1) * 3.0 ** -j for j in range(1, K + 1))
    counts[min(int(x * BINS), BINS - 1)] += 1


def kept(i):
    """Whether the i-th interval of length 1/81 is in the fourth stage: its four ternary digits are 0 or 2."""
    return all(d != 1 for d in (i // 27, i // 9 % 3, i // 3 % 3, i % 3))


assert sum(kept(i) for i in range(BINS)) == 16
assert all(counts[i] == 0 for i in range(BINS) if not kept(i))
sd = (N / 16 * 15 / 16) ** 0.5
assert all(abs(counts[i] - N / 16) < 5 * sd for i in range(BINS) if kept(i))

ALT = ("Two panels. (a) The Cantor function on the unit square, a staircase with flat steps at 1/2 over the middle "
       "third and at 1/4 and 3/4 over the middle thirds of the outer thirds. (b) A histogram on [0, 1] with sixteen "
       "thin bars of about the same height, about 5, in four groups of four, and gaps where the Cantor set has "
       "holes; the largest gap is over the middle third.")


@figure("p3-pspace-cantor", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def cantor(a, b):
    a.axes(0, 1.05, 0, 1, xlabel="x", ylabel="F(x)", xticks=[1 / 3, 2 / 3, 1],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticks=[0.25, 0.5, 0.75, 1],
           yticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"], origin=(0, 0), over=0.08)
    a.curve(cantor_graph(0.0, 1.0, 0.0, 1.0, 8), color="accent")
    a.caption = "the Cantor function"
    top = 6.0
    b.axes(0, 1.05, 0, top, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticks=[2, 4, 6], origin=(0, 0), over=0.4)
    for i, n in enumerate(counts):
        if n:
            h = n / N * BINS
            x0, x1 = i / BINS, (i + 1) / BINS
            b.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], color="accent", edge="accent", width=0.3)
    b.helper((0, BINS / 16), (1, BINS / 16))
    b.caption = r"$10\,000$ simulated values"
