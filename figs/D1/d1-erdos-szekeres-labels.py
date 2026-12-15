"""D1, Chapter 4, fig:erdos-szekeres-labels. A sequence of ten numbers with the pair labels of the proof.

The sequence 4, 7, 2, 9, 5, 1, 8, 3, 10, 6 is drawn as points (i, a_i). Above each point stands its label (u_i, d_i):
the length of a longest increasing and of a longest decreasing subsequence that ends at a_i. The increasing
subsequence 4, 7, 9, 10 of length 4 is joined by segments in the accent colour. The method: the program computes
the labels by the O(n^2) rule, checks that the ten labels are different, that nine of them lie in {1, 2, 3}^2 and
the tenth is (4, 1), and that the marked subsequence increases and has the length u = 4 of its last term.
"""

from mhb.figlib import FULL, figure

A = [4, 7, 2, 9, 5, 1, 8, 3, 10, 6]
N = len(A)
UP, DOWN = [1] * N, [1] * N
for i in range(N):
    for j in range(i):
        if A[j] < A[i]:
            UP[i] = max(UP[i], UP[j] + 1)
        if A[j] > A[i]:
            DOWN[i] = max(DOWN[i], DOWN[j] + 1)
LABELS = list(zip(UP, DOWN))
assert len(set(LABELS)) == N
assert sorted(p for p in LABELS if max(p) <= 3) == sorted((u, d) for u in range(1, 4) for d in range(1, 4))
assert [p for p in LABELS if max(p) > 3] == [(4, 1)]
CHAIN = [0, 1, 3, 8]
assert [A[i] for i in CHAIN] == [4, 7, 9, 10] and UP[CHAIN[-1]] == len(CHAIN)

ALT = ("Ten dots at the heights 4, 7, 2, 9, 5, 1, 8, 3, 10, 6, from left to right. Above the dots stand the pairs "
       + ", ".join(f"({u}, {d})" for u, d in LABELS) + ". The dots at heights 4, 7, 9 and 10 are joined by a "
       "coloured line, an increasing subsequence of length 4.")

DX, DY = 0.47, 0.2


@figure("d1-erdos-szekeres-labels", size=(FULL, 2.6), alt=ALT)
def labels(c):
    c.segment((-0.3, 0), (N * DX - 0.1, 0), color="ink", width=0.5)
    for i, a in enumerate(A):
        c.segment((i * DX, 0), (i * DX, a * DY), color="light", width=0.6)
        c.label((i * DX, 0), str(a), pos="below", size="footnotesize")
    c.path([(i * DX, A[i] * DY) for i in CHAIN], color="accent", width=1.3)
    for i, a in enumerate(A):
        hot = i in CHAIN
        c.point((i * DX, a * DY), r=2.4, color="accent" if hot else "ink")
        c.label((i * DX, a * DY), f"({UP[i]},{DOWN[i]})", pos="left" if i == 0 else "above", size="footnotesize",
                color="accent" if hot else "ink", gap=4)
