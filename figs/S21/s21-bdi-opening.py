"""S21, Chapter 12, fig:bdi-opening (index.md).

The distribution Bin(10, 0.7) of the number of baskets in 10 free throws. The tallest bar is at k = 7, with the
probability 120 * 0.7^7 * 0.3^3, about 0.267; the mean is 7.
"""
from math import comb, isclose

from mhb.figlib import FULL, figure, tint

N, P = 10, 0.7
PROB = [comb(N, k) * P**k * (1 - P) ** (N - k) for k in range(N + 1)]
assert isclose(sum(PROB), 1) and isclose(sum(k * p for k, p in enumerate(PROB)), 7)
assert max(range(N + 1), key=PROB.__getitem__) == 7 and abs(PROB[7] - 0.2668) < 1e-4
S = 10  # one unit of probability is S units of height


@figure("s21-bdi-opening", size=(FULL * 0.75, 2.2), aspect="auto", alt="A bar chart with the number of baskets k from 0 to 10 on the horizontal axis. The bars are close to 0 up to k = 3, then rise to about 0.10 at 5, 0.20 at 6 and 0.27 at 7, the tallest bar, and fall to 0.23 at 8, 0.12 at 9 and 0.03 at 10.")
def opening(c):
    c.axes(-0.6, 10.6, 0, 3, xlabel="k", ylabel="", xticks=range(11), yticks=[0, 1, 2, 3],
           yticklabels=["0", "0.1", "0.2", "0.3"], origin=(-0.6, 0), zero="")
    for k, p in enumerate(PROB):
        fill = tint("accent", 0.3) if k == 7 else tint("accent", 0.6)
        c.polygon([(k - 0.32, 0), (k + 0.32, 0), (k + 0.32, S * p), (k - 0.32, S * p)], fill=fill, color="accent")
    c.label((7, S * PROB[7]), "0.267", pos="above", size="footnotesize")
