"""S21, Chapter 12, fig:bdi-tail (05-bdi-decide.md).

Bin(20, 1/2). The bars at distance at least 6 from the mean 10 (k <= 4 and k >= 16) are dark; together they have the
probability 2 * 6196 / 2^20, about 0.0118.
"""
from math import comb, isclose

from mhb.figlib import FULL, figure, tint

N = 20
PROB = [comb(N, k) / 2**N for k in range(N + 1)]
TAIL = [k for k in range(N + 1) if abs(k - 10) >= 6]
assert TAIL == [0, 1, 2, 3, 4, 16, 17, 18, 19, 20]
assert sum(comb(N, k) for k in range(16, 21)) == 6196 and isclose(sum(PROB[k] for k in TAIL), 12392 / 2**20)
S = 10


@figure("s21-bdi-tail", size=(FULL * 0.8, 2.1), aspect="auto", alt="A bar chart of the number of heads in 20 tosses of a fair coin, symmetric about 10, with the tallest bar about 0.18. The bars from 0 to 4 and from 16 to 20 are dark and so short that they are hard to see. A label says that the dark bars together have the probability 0.012.")
def tail(c):
    c.axes(-0.8, 20.8, 0, 2, xlabel="k", ylabel="", xticks=[0, 4, 10, 16, 20], yticks=[0, 1, 2],
           yticklabels=["0", "0.1", "0.2"], origin=(-0.8, 0), zero="")
    for k, p in enumerate(PROB):
        dark = k in TAIL
        c.polygon([(k - 0.36, 0), (k + 0.36, 0), (k + 0.36, S * p), (k - 0.36, S * p)],
                  fill=tint("accent", 0.0) if dark else tint("accent", 0.7), color="accent")
    for x0 in (2, 18):
        c.arrow((x0, 0.55), (x0, 0.12), color="ink")
    c.text((2, 0.75), "0.0059", pos="center", size="footnotesize")
    c.text((18, 0.75), "0.0059", pos="center", size="footnotesize")
