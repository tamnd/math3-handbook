"""C1, Chapter 6, fig:qdr-newton-cotes-weights. The weights of the closed Newton-Cotes rules for n = 2, ..., 12.

The weights are computed in exact fractions from the moment equations, as the Go function NewtonCotesWeights, and
divided by n, so that they sum to 1 on [0, 1]. The program checks the sums, the symmetry, that all weights are
positive for n <= 7 and n = 9, that n = 8, 10, 11, 12 have negative weights, and that the sum of the absolute values
of the weights for n = 12 is about 7.5.
"""

from fractions import Fraction

from _qdr import newton_cotes_weights
from mhb.figlib import FULL, figure, style

NS = list(range(2, 13))
W = {n: [w / n for w in newton_cotes_weights(n)] for n in NS}
for n in NS:
    assert sum(W[n]) == 1 and W[n] == W[n][::-1]
    assert (min(W[n]) < 0) == (n in (8, 10, 11, 12)), n
assert abs(float(sum(abs(w) for w in W[12])) - 7.53) < 0.01
assert W[8][4] == Fraction(-3632, 2835 * 8)
SCALE = 0.6

ALT = ("Eleven rows, one for each n from 2 at the top to 12 at the bottom. In each row, n + 1 vertical bars stand at "
       "the equally spaced nodes across [0, 1], with heights equal to the weights. For small n all bars point up. "
       "For n = 8 and from n = 10 on, some bars point down (accent), and the bars for n = 12 are much longer than "
       "the others, up and down.")


@figure("c1-qdr-newton-cotes-weights", size=(FULL, 3.4), aspect="auto", alt=ALT)
def weights(c):
    for r, n in enumerate(NS):
        y0 = -r
        c.segment((0, y0), (1, y0), color="muted", width=style.CONSTR)
        c.label((0, y0), f"n = {n}", pos="left", size="scriptsize", math=False, gap=8)
        for j, w in enumerate(W[n]):
            x, h = j / n, float(w) * SCALE
            neg = w < 0
            c.segment((x, y0), (x, y0 + h), color="accent" if neg else "ink",
                      width=style.CURVE if neg else style.VECTOR)
    c.label((0, -len(NS) + 0.4), "0", pos="below", size="scriptsize", math=True)
    c.label((1, -len(NS) + 0.4), "1", pos="below", size="scriptsize", math=True)
