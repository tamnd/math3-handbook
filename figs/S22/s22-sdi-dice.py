"""S22, Chapter 8, fig:sdi-dice (04-sdi-mean.md).

The exact distribution of the mean of n rolls of a fair die, for n = 1, 2 and 5, computed by adding up the chances
of all sums. All three are centred at 3.5; their SDs are sigma / sqrt(n) with sigma = sqrt(35/12), about 1.71, 1.21
and 0.76. Each bar has the area equal to its probability, so the three panels compare.
"""
import math
from fractions import Fraction

from mhb.figlib import FULL, figure
from s22_infer_draw import bars, convolve

DIE = {v: Fraction(1, 6) for v in range(1, 7)}
SIGMA = math.sqrt(35 / 12)


def mean_dist(n):
    """The distribution of the mean of n rolls: value -> probability."""
    return {Fraction(s, n): p for s, p in convolve(DIE, n).items()}


for n in (1, 2, 5):
    d = mean_dist(n)
    m = sum(v * p for v, p in d.items())
    var = sum((v - m) ** 2 * p for v, p in d.items())
    assert m == Fraction(7, 2) and var == Fraction(35, 12) / n


@figure("s22-sdi-dice", size=(FULL, 1.8), panels=3, share=True, aspect="auto", alt="Three bar charts of the mean of n rolls of a die on the same scale from 1 to 6. (a) For one roll, six bars of equal height. (b) For two rolls, a triangle of bars with the peak at 3.5. (c) For five rolls, a narrow bell shape centred at 3.5.")
def dice(a, b, c):
    for k, n in ((a, 1), (b, 2), (c, 5)):
        d = mean_dist(n)
        w = 1 / n
        k.axes(0.5, 6.5, 0, 0.6, xticks=[1, 2, 3, 4, 5, 6], yticks=(), xlabel=r"\bar{x}", ylabel="",
               origin=(0.5, 0), zero="", over=0.3)
        bars(k, [(float(v), float(p) / w) for v, p in d.items()], w, edge="ink" if n < 5 else "muted",
             lw=0.4 if n < 5 else 0.15)
        k.caption = f"$n = {n}$"
