"""D12, Chapter 8, fig:dyp-held-karp. The subsets of four cities as a lattice of states.

The cities are 0 (the start) and 1, 2, 3, 4, with the distances of the matrix DIST. The program fills the table
C(S, j) of alg:dyp-held-karp for all nonempty S of {1, 2, 3, 4} and j in S, and checks that it has 32 states, that
the shortest tour has length 21, and that a search of all 24 orders agrees. It walks back from the best last city
to find the chain of subsets of the tour. The figure draws the 16 subsets in levels by size, with a line from S to
S + {j}; each subset shows its number of states |S|. The chain of the best tour is in the accent colour, with
C(S, j) at each of its subsets.
"""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure, style, tint

DIST = [[0, 3, 8, 5, 6],
        [3, 0, 4, 7, 9],
        [8, 4, 0, 6, 5],
        [5, 7, 6, 0, 4],
        [6, 9, 5, 4, 0]]
CITIES = [1, 2, 3, 4]
C = {}
for j in CITIES:
    C[(frozenset([j]), j)] = DIST[0][j]
for size in range(2, 5):
    for s in combinations(CITIES, size):
        S = frozenset(s)
        for j in S:
            C[(S, j)] = min(C[(S - {j}, i)] + DIST[i][j] for i in S - {j})
FULLSET = frozenset(CITIES)
LAST = min(CITIES, key=lambda j: C[(FULLSET, j)] + DIST[j][0])
BEST = C[(FULLSET, LAST)] + DIST[LAST][0]
assert len(C) == 32 and BEST == 21
assert min(DIST[0][p[0]] + sum(DIST[p[k]][p[k + 1]] for k in range(3)) + DIST[p[3]][0]
           for p in permutations(CITIES)) == 21
CHAIN, S, j = [], FULLSET, LAST
while True:
    CHAIN.append((S, j))
    if len(S) == 1:
        break
    i = min(S - {j}, key=lambda i: C[(S - {j}, i)] + DIST[i][j])
    assert C[(S - {j}, i)] + DIST[i][j] == C[(S, j)]
    S, j = S - {j}, i
CHAIN.reverse()
TOUR = [0] + [j for _, j in CHAIN] + [0]


def name(S):
    return "\\{" + ",".join(str(x) for x in sorted(S)) + "\\}" if S else "\\emptyset"


ALT = ("Sixteen subsets of the cities 1, 2, 3, 4 in five rows by size, from the empty set at the bottom to the full set "
       "at the top, with a line from each set to each set with one more city. Each set is labelled with its number "
       "of states. The chain " + ", ".join(name(S).replace("\\", "") for S, _ in CHAIN) +
       " is in the accent colour, with the values " + ", ".join(f"C = {C[(S, j)]} at the last city {j}" for S, j in CHAIN) +
       f". The tour {' '.join(map(str, TOUR))} has length 21.")

POS = {}
for size in range(5):
    sets = [frozenset(s) for s in combinations(CITIES, size)]
    for k, S in enumerate(sets):
        POS[S] = ((k - (len(sets) - 1) / 2) * 1.9, size * 0.62)


@figure("d12-dyp-held-karp", size=(FULL, 3.0), alt=ALT)
def lattice(c):
    chain = {S: j for S, j in CHAIN}
    chain[frozenset()] = 0
    for S in POS:
        for j in CITIES:
            if j not in S:
                T = S | {j}
                hot = S in chain and T in chain and chain[T] == j
                c.segment((POS[S][0], POS[S][1] + 0.13), (POS[T][0], POS[T][1] - 0.13),
                          color="accent" if hot else "muted", width=style.VECTOR if hot else 0.3)
    for S, (x, y) in POS.items():
        hot = S in chain
        c.polygon([(x - 0.5, y - 0.13), (x + 0.5, y - 0.13), (x + 0.5, y + 0.13), (x - 0.5, y + 0.13)],
                  color="accent" if hot else "muted", width=style.CTRL,
                  fill=tint("accent", 0.6) if hot else "white")
        c.label((x, y), name(S), pos="center", size="scriptsize")
        if S:
            c.label((x + 0.52, y), str(len(S)), pos="right", size="tiny", color="muted")
    for S, j in CHAIN:
        x, y = POS[S]
        c.label((x - 0.52, y), f"C={C[(S, j)]}", pos="left", size="tiny", color="accent")
