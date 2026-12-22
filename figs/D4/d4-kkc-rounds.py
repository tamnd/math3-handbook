"""D4, Chapter 12, fig:kkc-rounds. The random set W of the proof of the Park-Pham theorem, built in rounds, for
l = 8, so r = floor(log2 8) + 1 = 4 rounds, on a ground set of 24 points.

The method: each round W_i holds each of the 24 points with probability p_w = 0.2, independently, drawn with
random.Random(2026). The bound of round i is l_i = floor(l_(i-1) / 2), so l_1, ..., l_4 = 4, 2, 1, 0. The bottom row
is the union W. The program checks the bounds, the number of rounds, and the counts of the caption.
"""

import random

from mhb.figlib import FULL, figure

N, PW, SEED, ELL = 24, 0.2, 2026, 8
rng = random.Random(SEED)
ROUNDS = ELL.bit_length()
assert ROUNDS == 4
WS = [{x for x in range(N) if rng.random() < PW} for _ in range(ROUNDS)]
UNION = set().union(*WS)
BOUNDS = []
b = ELL
for _ in range(ROUNDS):
    b //= 2
    BOUNDS.append(b)
assert BOUNDS == [4, 2, 1, 0]
SIZES = [len(w) for w in WS]
assert SIZES == [3, 3, 4, 1], SIZES
assert len(UNION) == 10, len(UNION)
assert abs((1 - (1 - PW) ** 4) - 0.5904) < 1e-12

ALT = ("Five rows of 24 dots. The first four rows are the rounds W_1 to W_4, each with its chosen dots filled: 3, 3, "
       "4 and 1 dots. On the right of each round is its bound: 4, 2, 1 and 0. The bottom row is the union W, with "
       "10 filled dots.")

STEP = 0.32


@figure("d4-kkc-rounds", size=(FULL, 2.2), aspect="auto", alt=ALT)
def rounds(c):
    rows = WS + [UNION]
    for i, w in enumerate(rows):
        y = -i * 0.55 - (0.25 if i == ROUNDS else 0)
        for x in range(N):
            if x in w:
                c.point((x * STEP, y), r=2.2, color="accent")
            else:
                c.point((x * STEP, y), r=1.1, color="muted")
        name = f"W_{i + 1}" if i < ROUNDS else "W"
        c.label((-0.25, y), name, pos="left", size="footnotesize")
        if i < ROUNDS:
            c.label(((N - 1) * STEP + 0.25, y), rf"\ell_{i + 1} = {BOUNDS[i]}", pos="right", size="footnotesize")
    y = -(ROUNDS - 1) * 0.55 - 0.4
    c.segment((-0.1, y), ((N - 1) * STEP + 0.1, y), color="light", width=0.6)
