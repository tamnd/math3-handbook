"""G1, Chapter 10, fig:metz-weights. The terms of the metric D of thm:metz-countable-product.

For n = 0, ..., 9 a bar of height 2^{-n} min(d_n, 1) stands under a dashed outline of height 2^{-n}, the bound of
the term. The distances d_n are fixed sample values; some exceed 1 and so fill their outline. A vertical line at
N = 4 splits the terms, and the program checks that the terms from N on add up to at most 2^{1 - N}.
"""

from mhb.figlib import FULL, figure

D = [0.3, 1.7, 0.6, 0.2, 2.5, 0.9, 1.2, 0.4, 3.0, 0.7]
N = 4
H = 2.0  # drawing height of the bound 2^0
TERMS = [2 ** -n * min(d, 1) for n, d in enumerate(D)]
assert all(t <= 2 ** -n for n, t in enumerate(TERMS))
assert sum(TERMS[N:]) <= 2 ** (1 - N)
ALT = ("A bar chart with ten bars for n from 0 to 9. Above each bar a dashed outline shows the bound two to the "
       "minus n, so the outlines halve in height from left to right. Each solid bar fills part or all of its "
       "outline. A vertical line between bars 3 and 4 is labelled N, and the bars to its right are all small.")


@figure("g1-metz-weights", size=(FULL * 0.8, 1.9), aspect="auto", alt=ALT)
def weights(c):
    c.segment((-0.6, 0), (10.0, 0), color="ink", width=0.6)
    for n, t in enumerate(TERMS):
        x0, x1 = n + 0.1, n + 0.8
        c.path([(x0, 0), (x0, H * 2 ** -n), (x1, H * 2 ** -n), (x1, 0)], color="muted", width=0.6, dash="dashed")
        if t > 0:
            c.region([(x0, 0), (x0, H * t), (x1, H * t), (x1, 0)], color="accent", k=0.35, edge="accent", width=0.6)
        c.label((n + 0.45, 0), str(n), pos="below", size="scriptsize")
    c.segment((N - 0.05, -0.05), (N - 0.05, 1.4), color="ink", width=0.8)
    c.label((N - 0.05, 1.4), "N", pos="above", size="scriptsize")
    c.label((N + 2.5, 0.7), r"\text{tail} \le 2^{1 - N}", pos="center", size="scriptsize")
    c.label((0.85, 1.9), r"2^{-n}", pos="right", size="scriptsize", color="muted")
    c.view(-0.8, 10.2, -0.45, 2.2)
