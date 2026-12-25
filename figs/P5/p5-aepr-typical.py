"""P5, Chapter 4, fig:aepr-typical. The words of 1000 bits by their number of ones, counted in two ways.

Left each word has the same weight, so the law is the binomial law with the chance 1/2. Right each word has its
probability under the coin with the chance 0.1. The program finds the typical set for the distance 0.05 from its
definition, and checks its part of all words, 2^-489.6, and its probability 0.898.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N, A = 1000, 0.1
H = -A * math.log2(A) - (1 - A) * math.log2(1 - A)
SET = [k for k in range(N + 1) if abs(-(k * math.log2(A) + (N - k) * math.log2(1 - A)) / N - H) <= 0.05]
assert (SET[0], SET[-1], len(SET)) == (85, 115, 31)
WORDS = [float(Fraction(math.comb(N, k), 2**N)) for k in range(N + 1)]
COIN = [float(Fraction(math.comb(N, k) * 9**(N - k), 10**N)) for k in range(N + 1)]
assert abs(math.log2(sum(WORDS[k] for k in SET)) + 489.6) < 0.06
assert abs(sum(COIN[k] for k in SET) - 0.898) < 5e-4
assert sum(WORDS[450:551]) > 0.998


def hill(law):
    return [(k, w) for k, w in enumerate(law) if w > 2e-5]


ALT = ("Two panels with the number of ones from 0 to 1000 on the horizontal axis. A narrow shaded band stands at 85 to "
       "115 ones in both. Left: the law is a hill around 500 ones with the top 0.025, far from the band. Right: the "
       "law is a hill around 100 ones with the top 0.042, and about nine tenths of it lie in the band.")


@figure("p5-aepr-typical", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def typical(a, b):
    for c, law, words in ((a, WORDS, "each word counts the same"), (b, COIN, "each word with its probability")):
        c.region([(85, 0), (85, 0.048), (115, 0.048), (115, 0)], color="accent", k=0.7)
        c.axes(0, 1060, 0, 0.048, xlabel="", ylabel="", xticks=[100, 500, 1000], yticks=[0.02, 0.04], over=0.0025)
        c.curve(hill(law), color="ink", width=1.0)
        c.caption = words
