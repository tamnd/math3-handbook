"""D1, Chapter 4, fig:divisor-chains. The numbers 1, ..., 20 sorted into ten chains m, 2m, 4m, ... with m odd.

Each column is one box of the proof: the numbers m 2^k up to 20 for one odd m, from m at the bottom upwards, each
number twice the one below it. Any eleven numbers from 1 to 20 put two in one column, and the smaller divides the
larger. The method: the program builds the chains, checks that they are ten disjoint sets that cover 1 to 20, that
in each chain each number divides the next, and checks by brute force over all 11-subsets of {1, ..., 20} that each
has a pair a | b with a < b, while the 10-set {11, ..., 20} has none.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

N = 10
CHAINS = []
for m in range(1, 2 * N, 2):
    ch, x = [], m
    while x <= 2 * N:
        ch.append(x)
        x *= 2
    CHAINS.append(ch)
assert len(CHAINS) == N and sorted(x for ch in CHAINS for x in ch) == list(range(1, 2 * N + 1))
assert all(b == 2 * a for ch in CHAINS for a, b in zip(ch, ch[1:]))


def has_pair(s):
    return any(b % a == 0 for a, b in combinations(sorted(s), 2))


assert not has_pair(range(N + 1, 2 * N + 1))
assert all(has_pair(s) for s in combinations(range(1, 2 * N + 1), N + 1))

ALT = ("Ten columns of numbers, one for each odd number from 1 to 19. The columns read, from bottom to top: 1, 2, 4, "
       "8, 16; 3, 6, 12; 5, 10, 20; 7, 14; 9, 18; and then 11, 13, 15, 17 and 19 alone in their columns. Small "
       "arrows go up each column, from each number to its double.")

DX, DY, R = 0.48, 0.42, 0.15


@figure("d1-divisor-chains", size=(FULL, 2.4), alt=ALT)
def chains(c):
    for j, ch in enumerate(CHAINS):
        x = j * DX
        for k, v in enumerate(ch):
            if k > 0:
                c.segment((x, (k - 1) * DY + R), (x, k * DY - R), color="muted", width=0.7, arrow="->")
            c.circle((x, k * DY), R, color="accent" if k == 0 else "ink", width=0.8,
                     fill=tint("accent", 0.8) if k == 0 else None)
            c.label((x, k * DY), str(v), pos="center", size="footnotesize")
        c.label((x, -R), f"m = {ch[0]}", pos="below", size="scriptsize", color="muted")
