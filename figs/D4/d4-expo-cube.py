"""D4, Chapter 7, fig:expo-cube. A set in the cube {0, 1}^400 and its neighborhood of radius t.

The method: the set A is the Hamming ball of the points of weight at most k = 177, the least k with
|A| >= 2^400/100; its measure is 0.01216. A point of weight w > k is at Hamming distance w - k from A, so the
neighborhood of radius t is the set of the points of weight at most k + t. The program plots the law of the weight,
Binomial(400, 1/2), with exact fractions, and shades A and its neighborhood. For epsilon = 0.01 the theorem
thm:expo-cube gives the radius sqrt(2 ln 100) sqrt(400) = 60.70 and the measure at least 0.99. The program checks
k, the measure of A, the radius, that the neighborhood of radius 60 has measure 1 - 8.5e-5 and that the measure
first reaches 0.99 at the radius 46, with 0.9907.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 400
PMF = [Fraction(math.comb(N, w), 2 ** N) for w in range(N + 1)]
CDF = [sum(PMF[:w + 1]) for w in range(N + 1)]
K = next(w for w in range(N + 1) if CDF[w] >= Fraction(1, 100))
RADIUS = math.sqrt(2 * math.log(100)) * math.sqrt(N)
T99 = next(t for t in range(N) if CDF[K + t] >= Fraction(99, 100))
assert K == 177 and round(float(CDF[K]), 5) == 0.01216 and round(RADIUS, 2) == 60.70
assert round(float(1 - CDF[K + 60]), 6) == 0.000085 and T99 == 46 and round(float(CDF[K + T99]), 4) == 0.9907

ALT = ("The law of the weight of a uniform point of the cube {0, 1}^400, a bell centered at 200. The set A of the "
       "points of weight at most 177 has measure 0.0122 and is shaded in color. The points within Hamming distance 60 "
       "of A, of weight at most 237, have measure more than 0.9999; a dashed line at weight 223 marks the radius 46, "
       "where the measure first reaches 0.99. The theorem guarantees 0.99 at the radius 60.70.")


def y(w):
    return float(PMF[w]) * 25  # the peak, at w = 200, is about 1


@figure("d4-expo-cube", size=(FULL, 2.2), aspect="auto", alt=ALT)
def cube(c):
    c.axes(140, 262, 0, 1.1, xlabel="w", ylabel="", xticks=[150, 177, 200, 223, 237, 250], yticks=(),
           origin=(140, 0), zero="")
    c.region([(140, 0)] + [(w, y(w)) for w in range(140, K + 1)] + [(K, 0)], color="accent", edge="accent",
             width=0.5)
    c.region([(K, 0)] + [(w, y(w)) for w in range(K, K + 61)] + [(K + 60, 0)], color="light", edge="muted",
             width=0.5)
    c.curve([(w, y(w)) for w in range(140, 263)], color="ink", width=0.8)
    c.segment((K + T99, 0), (K + T99, 1.05), color="muted", width=0.5, dash="dashed")
    c.label((165, 0.35), "A", pos="above", math=True, size="footnotesize")
    c.label((K + T99, 1.05), "0.99", pos="above", math=False, size="footnotesize")
    c.label((250, 0.35), "t = 60", pos="above", math=True, size="footnotesize")
