"""P5, Chapter 6, fig:lziv-opening. The guess of the estimator of Krichevsky and Trofimov along 60 flips of a coin.

The flips come from the generator of examples/P5/universal with the seed 1 and the chance 0.3. The program computes the
guess before each flip, and checks the two costs of the caption.
"""

import math

from mhb.figlib import FULL, figure

N, CHANCE = 60, 0.3


def uniform(seed):
    """The generator SplitMix64 of examples/P5/universal, as numbers in [0, 1)."""
    word, state = (1 << 64) - 1, seed
    while True:
        state = (state + 0x9E3779B97F4A7C15) & word
        z = (state ^ state >> 30) * 0xBF58476D1CE4E5B9 & word
        z = (z ^ z >> 27) * 0x94D049BB133111EB & word
        yield ((z ^ z >> 31) >> 11) / 2**53


def coin(seed, n, p):
    g = uniform(seed)
    return [int(next(g) < p) for _ in range(n)]


FLIPS = coin(1, N, CHANCE)
GUESS, cost, seen = [], 0.0, [0, 0]
for bit in FLIPS:
    GUESS.append((seen[1] + 0.5) / (sum(seen) + 1))
    cost -= math.log2(GUESS[-1] if bit else 1 - GUESS[-1])
    seen[bit] += 1
assert seen == [46, 14]
assert abs(cost - 50.3) < 0.05
assert abs(-seen[1] * math.log2(CHANCE) - seen[0] * math.log2(1 - CHANCE) - 48.0) < 0.05
assert GUESS[0] == 0.5 and GUESS[3] == 1 / 8

ALT = ("A row of 60 places. A dot stands at the height 1 for each of the 14 ones and at the height 0 for each of the 46"
       " zeros. A step line starts at 0.5, falls to 0.06 during the first eight zeros, rises to 0.28 near the place "
       "27, where many ones come together, and then stays between 0.21 and 0.29. A dashed horizontal "
       "line has the height 0.3.")
assert abs(GUESS[8] - 0.056) < 1e-3 and 0.275 < GUESS[26] < 0.285
assert all(0.21 < g < 0.29 for g in GUESS[26:])


@figure("p5-lziv-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    low = -0.14
    c.axes(0, 61, low, 1.05, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[0, 0.3, 0.5, 1],
           origin=(0, low), over=0.0, zero="")
    c.segment((0, CHANCE), (60.5, CHANCE), color="ink", width=0.8, dash="dashed")
    c.curve([p for k, g in enumerate(GUESS) for p in ((k + 0.5, g), (k + 1.5, g))])
    for k, bit in enumerate(FLIPS):
        c.point((k + 1, bit), color="ink", r=1.5)
