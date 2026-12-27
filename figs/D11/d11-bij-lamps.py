"""D11, Chapter 7, fig:bij-lamps. The map of IMO 2008, Problem 5 for n = 2 lamps on each side and k = 4 steps.

A sequence of k switches is drawn as a table with a row for each step and a column for each of the 2n lamps; the
switched lamp of a step is a dot. The map replaces each switch of lamp n + i by a switch of lamp i. Left: the
sequence 1, 1, 1, 2, which switches only lamps 1 and 2 and ends with lamps 1 and 2 on. Right: the 2^(k - n) = 4
sequences that the map sends to it. Each one chooses, for the three switches of lamp 1, an even number to move to
lamp 3. The method: the program lists all 4^4 sequences, keeps those that end with lamps 1, 2 on and 3, 4 off, applies
the map, and checks that each sequence of the second kind has exactly 4 preimages, and that N = 32 and M = 8.
"""

import itertools

from mhb.figlib import FULL, figure, tint

N, K = 2, 4
END = (1,) * N + (0,) * N


def final(seq):
    st = [0] * (2 * N)
    for s in seq:
        st[s] ^= 1
    return tuple(st)


ALL = [q for q in itertools.product(range(2 * N), repeat=K) if final(q) == END]
GOODM = [q for q in ALL if all(s < N for s in q)]
assert len(ALL) == 32 and len(GOODM) == 8


def fold(q):
    return tuple(s % N for s in q)


assert all(sum(1 for q in ALL if fold(q) == m) == 2 ** (K - N) for m in GOODM)
TARGET = (0, 0, 0, 1)
PRE = [q for q in ALL if fold(q) == TARGET]
assert TARGET in GOODM and len(PRE) == 4

ALT = ("Left: a table with four rows, the steps 1 to 4, and four columns, the lamps 1 to 4, with dots in lamp 1 at "
       "steps 1, 2 and 3 and in lamp 2 at step 4. Right: four smaller tables of the same kind. In each, lamp 2 is "
       "switched at step 4, and of the three switches at steps 1 to 3, either none or two are moved from lamp 1 to "
       "lamp 3. The two columns of the lamps 3 and 4 are gray in every table.")
S = 0.26


def table(c, x0, q, label=True):
    for r in range(K):
        for l in range(2 * N):
            x, y = x0 + l * S, -r * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                      fill=tint("ink", 0.92) if l >= N else "white")
        c.point((x0 + q[r] * S + S / 2, -r * S + S / 2), r=2.0, color="accent" if q[r] >= N else "ink")
    if label:
        for l in range(2 * N):
            c.label((x0 + l * S + S / 2, S + 0.02), str(l + 1), pos="above", size="scriptsize")
        for r in range(K):
            c.label((x0 - 0.05, -r * S + S / 2), str(r + 1), pos="left", size="scriptsize")


@figure("d11-bij-lamps", size=(FULL, 1.8), panels=2, ratios=(1.0, 2.6), share=True, alt=ALT)
def lamps(left, right):
    table(left, 0, TARGET)
    left.label((2 * N * S / 2, -K * S - 0.05), r"\text{in } M", pos="below", size="scriptsize")
    for i, q in enumerate(PRE):
        table(right, i * (2 * N * S + 0.35), q, label=(i == 0))
    right.label((2 * (2 * N * S + 0.35) - 0.17, -K * S - 0.05), r"\text{the four sequences of } N \text{ above it}",
                pos="below", size="scriptsize")
