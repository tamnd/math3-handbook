"""P4, Chapter 4, fig:mixt-dumbbell. Two cliques with 8 vertices each, joined by one edge.

The shaded set is one clique, the set with the smallest conductance. The program checks the numbers of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 8
A = np.zeros((2 * N, 2 * N))
A[:N, :N] = 1
A[N:, N:] = 1
np.fill_diagonal(A, 0)
A[N - 1, N] = A[N, N - 1] = 1
deg = A.sum(axis=1)
vol = deg.sum()
assert vol == 2 * (N * N - N + 1) == 114
phi = 0.5 * A[:N, N:].sum() / deg[:N].sum()
assert abs(phi - 1 / 114) < 1e-15
# The second eigenfunction is positive on one clique and negative on the other.
second = np.linalg.eigh(A / np.sqrt(np.outer(deg, deg)))[1][:, -2]
assert (second[:N] * second[0] > 0).all() and (second[N:] * second[0] < 0).all()

R, D = 1.0, 3.6
LEFT = [(R * math.cos(2 * math.pi * k / N), R * math.sin(2 * math.pi * k / N)) for k in range(1, N + 1)]
RIGHT = [(D - x, y) for x, y in reversed(LEFT)]
POS = LEFT + RIGHT
assert np.allclose(POS[N - 1], (1, 0)) and np.allclose(POS[N], (D - 1, 0))

ALT = ("Two groups of 8 vertices on circles. Inside each group all pairs are joined by edges. One edge joins the right "
       "end of the left group to the left end of the right group. The left group is shaded and called A.")


@figure("p4-mixt-dumbbell", size=(FULL, 1.9), aspect="equal", alt=ALT)
def dumbbell(c):
    c.region([(1.28 * math.cos(t), 1.28 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)[:-1]],
             color="series1", k=0.88)
    for i in range(2 * N):
        for j in range(i):
            if A[i, j]:
                bridge = i - j == 1 and i == N
                c.path([POS[j], POS[i]], color="series2" if bridge else "muted", width=1.6 if bridge else 0.4)
    for p in POS:
        c.point(p, color="ink", r=2.0)
    c.label((-1.3, 0), r"A", pos="left")
    c.label((D / 2, 0.02), r"Q(A, A^c) = \tfrac{1}{228}", pos="above", size="footnotesize", gap=5)
    c.label((D + 1.2, 0), r"\pi(A) = \tfrac12", pos="right", size="footnotesize")
