"""D4, Chapter 11, fig:drnd-ramsey. The monochromatic K_4 in the coloring of K_n that prop:drnd-ramsey-coloring finds.

The method colors the edges of K_n in lexicographic order. For the next edge it keeps the conditional mean of the
number of monochromatic K_4 as low as it can: a copy of K_4 through the edge whose colored edges are all red, with f
uncolored edges, adds 2^{-f} to the mean if the edge goes red and loses it if the edge goes blue, and the same with the
colors swapped. The program colors the edge red when the red-only weight is at most the blue-only weight, so a tie
goes to red. It counts the monochromatic K_4 at the end for n = 4, ..., 24 and checks that each count is at most
binom(n, 4)/32, the mean of a random coloring, and the counts that the caption gives.
"""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure

K = 6


def method(n):
    sets = list(combinations(range(n), 4))
    idx = {s: i for i, s in enumerate(sets)}
    red, blue = [0] * len(sets), [0] * len(sets)
    for u, v in combinations(range(n), 2):
        through = [idx[tuple(sorted(t + (u, v)))] for t in combinations([w for w in range(n) if w not in (u, v)], 2)]
        wr = sum(1 << (red[i] + 1) for i in through if red[i] and not blue[i])
        wb = sum(1 << (blue[i] + 1) for i in through if blue[i] and not red[i])
        for i in through:
            if wr <= wb:
                red[i] += 1
            else:
                blue[i] += 1
    return sum(1 for i in range(len(sets)) if K in (red[i], blue[i]))


NS = list(range(4, 25))
COUNT = [method(n) for n in NS]


def bound(n):
    return comb(n, 4) / 32


assert all(x <= bound(n) for n, x in zip(NS, COUNT))
assert all(x == 0 for n, x in zip(NS, COUNT) if n <= 10)
assert COUNT[NS.index(11)] == 1
assert (COUNT[NS.index(17)], bound(17), COUNT[-1], bound(24)) == (23, 74.375, 180, 332.0625)

ALT = ("A plot of the number of monochromatic copies of K_4 against n, from 4 to 24. A curve shows the bound "
       "binomial n over 4 divided by 32, which rises to about 332 at n = 24. The dots of the method lie at 0 up to "
       "n = 10 and then rise below the curve, to 23 at n = 17 and 180 at n = 24.")


@figure("d4-drnd-ramsey", size=(FULL, 2.2), aspect="auto", alt=ALT)
def ramsey(c):
    # y is the count divided by 20, so that the two axes have units of one size
    c.axes(0, 25, 0, 17.5, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 5, 10, 15],
           yticklabels=["0", "100", "200", "300"])
    c.curve([(t, t * (t - 1) * (t - 2) * (t - 3) / 24 / 32 / 20) for t in [4 + j / 10 for j in range(201)]],
            color="muted", width=0.8)
    for n, x in zip(NS, COUNT):
        c.point((n, x / 20), color="accent", r=2.0)
    c.label((21, bound(21) / 20), r"\binom{n}{4} / 32", pos="above left", size="footnotesize", color="muted")
