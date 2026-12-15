"""D11, Chapter 12, fig:cgt-mirror. Two pairing strategies.

Left: the pegs of Putnam 2020, B2 with n = 10 holes and k = 4 pegs, both even. The holes are paired as (1, 2),
(3, 4), ..., (9, 10), and at the start each pair is full or empty. Top row: the start. Middle row: the first player
moves the peg of hole 2 to hole 7, and the pairs (1, 2) and (7, 8) are half full. Bottom row: the second player moves
the peg of hole 1 to hole 8, and every pair is full or empty again. Right: coins on a round table. The first player
puts a coin at the centre, and then answers each coin by the coin opposite through the centre. The method: the
program plays both moves and checks that each pair is full or empty after the answer, and checks that the answer
coins do not overlap the coins already on the table.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 10
START = {1, 2, 3, 4}


def paired(s):
    return all((2 * i - 1 in s) == (2 * i in s) for i in range(1, N // 2 + 1))


def answer(s, p, q):
    """The reply to the move p -> q: the other peg of the pair of p goes to the other hole of the pair of q."""
    mate = p + 1 if p % 2 else p - 1
    other = q + 1 if q % 2 else q - 1
    assert mate in s and other not in s and other > mate
    return mate, other


ROWS = [START]
S1 = (START - {2}) | {7}
assert not paired(S1)
M = answer(S1, 2, 7)
S2 = (S1 - {M[0]}) | {M[1]}
assert paired(START) and paired(S2) and M == (1, 8)
ROWS += [S1, S2]

R = 1.0
COIN = 0.12
TABLE = [(0.0, 0.0), (0.45, 0.35), (-0.2, -0.7), (0.62, -0.38)]
PAIRS = [(p, (-p[0], -p[1])) for p in TABLE[1:]]
ALL = [TABLE[0]] + [c for pr in PAIRS for c in pr]
for i in range(len(ALL)):
    assert math.hypot(*ALL[i]) + COIN <= R
    for j in range(i):
        assert math.dist(ALL[i], ALL[j]) >= 2 * COIN

ALT = ("Left: three rows of ten holes, pegs drawn as discs, with brackets under the pairs of holes. The first row has "
       "pegs in holes 1 to 4; the second has pegs in 1, 3, 4, 7 with an arrow from 2 to 7; the third has pegs in 3, 4, "
       "7, 8 with an arrow from 1 to 8. Right: a round table with a coin at the centre and three pairs of coins, each "
       "pair placed opposite each other through the centre, joined by dashed lines.")


@figure("d11-cgt-mirror", size=(FULL, 2.4), panels=2, alt=ALT, ratios=(1.7, 1.0), share=False)
def mirror(left, right):
    s, dy = 0.42, 0.75
    moves = [None, (2, 7), M]
    for r, occ in enumerate(ROWS):
        y = -r * dy
        for h in range(1, N + 1):
            x = (h - 1) * s
            left.circle((x, y), 0.13, color="ink", width=0.5, fill=tint("ink", 0.35) if h in occ else "white")
            if r == 0:
                left.label((x, y + 0.13), str(h), pos="above", size="tiny")
        for i in range(N // 2):
            x0 = 2 * i * s
            left.path([(x0 - 0.1, y - 0.2), (x0 - 0.1, y - 0.25), (x0 + s + 0.1, y - 0.25), (x0 + s + 0.1, y - 0.2)],
                      color="muted", width=0.5)
        if moves[r]:
            p, q = moves[r]
            xp, xq = (p - 1) * s, (q - 1) * s
            left.path([(xp, y + 0.14), ((xp + xq) / 2, y + 0.42), (xq, y + 0.14)], arrow="->", smooth=True,
                      color="accent", width=0.8)
    right.circle((0, 0), R, color="ink", width=0.8)
    right.circle(TABLE[0], COIN, color="ink", width=0.5, fill=tint("accent", 0.4))
    for k, (a, b) in enumerate(PAIRS):
        right.segment(a, b, color="muted", width=0.4, dash="dashed")
        right.circle(a, COIN, color="ink", width=0.5, fill=tint("ink", 0.6))
        right.circle(b, COIN, color="ink", width=0.5, fill=tint("accent", 0.4))
        right.label(a, str(k + 1), pos="center", size="tiny")
        right.label(b, str(k + 1), pos="center", size="tiny")
