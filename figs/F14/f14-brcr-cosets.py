"""F14, Chapter 5, fig:brcr-cosets. The four cosets p_k H in S_4 and the action of s_1, s_2, s_3 on them.

The program builds the cosets as sets of permutations and finds the edges and the loops.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

N = 4


def s(i):
    p = list(range(1, N + 1))
    p[i - 1], p[i] = p[i], p[i - 1]
    return tuple(p)


def mul(p, q):
    return tuple(p[q[i] - 1] for i in range(N))


H = {p for p in permutations(range(1, N + 1)) if p[-1] == N}
reps = {N: tuple(range(1, N + 1))}
for k in range(N - 1, 0, -1):
    reps[k] = mul(s(k), reps[k + 1])
coset = {k: frozenset(mul(p, h) for h in H) for k, p in reps.items()}
assert all(p[-1] == k for k, c in coset.items() for p in c)
move = {(i, k): next(m for m in coset if mul(s(i), reps[k]) in coset[m]) for i in range(1, N) for k in coset}
assert all(frozenset(mul(s(i), p) for p in coset[k]) == coset[m] for (i, k), m in move.items())
EDGES = {(i, k, m) for (i, k), m in move.items() if k < m}
LOOPS = {k: [i for i in range(1, N) if move[i, k] == k] for k in coset}
assert EDGES == {(1, 1, 2), (2, 2, 3), (3, 3, 4)} and LOOPS == {1: [2, 3], 2: [3], 3: [1], 4: [1, 2]}

ALT = ("Four circles in a row with the names p1 H, p2 H, p3 H and p4 H, joined by three edges with the labels s1, s2 and "
       "s3. Above each circle is a loop with the labels of the generators that keep the coset: s2 and s3 at the first "
       "circle, s3 at the second, s1 at the third, and s1 and s2 at the fourth.")


@figure("f14-brcr-cosets", size=(FULL, 1.45), alt=ALT)
def cosets(a):
    step, r = 2.6, 0.45
    for i, k, m in EDGES:
        a.segment((step * k + r, 0), (step * m - r, 0))
        a.label((step * (k + m) / 2, 0.22), f"s_{i}", pos="center", size="small")
    for k in coset:
        a.arc((step * k, 0.72), 0.38, -48, 228)
        a.circle((step * k, 0), r, fill="white", color="accent", width=1.2)
        a.label((step * k, 0), f"p_{k} H", pos="center", size="small")
        a.label((step * k, 1.34), r",\, ".join(f"s_{i}" for i in LOOPS[k]), pos="center", size="small")
