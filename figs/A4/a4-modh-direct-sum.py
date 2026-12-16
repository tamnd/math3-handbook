"""A4, Chapter 8, fig:modh-direct-sum. Z/6 as the internal direct sum of N = {0, 3} and K = {0, 2, 4}.

The cell in the row of n in N and the column of k in K holds n + k modulo 6. The program checks that N and K are
submodules, that N and K meet in 0, and that the six cells hold each element of Z/6 once.
"""

from mhb.figlib import figure

N = [0, 3]
K = [0, 2, 4]
for S in (N, K):
    assert all((a + b) % 6 in S and (r * a) % 6 in S for a in S for b in S for r in range(6))
assert set(N) & set(K) == {0}
CELLS = {(n, k): (n + k) % 6 for n in N for k in K}
assert sorted(CELLS.values()) == list(range(6))

ALT = ("A grid of two rows and three columns. The rows are labelled 0 and 3, the elements of N, and the columns 0, 2 "
       "and 4, the elements of K. The top row holds 0, 2, 4 and the bottom row holds 3, 5, 1, each cell the sum of "
       "its row label and its column label modulo 6.")

S = 0.6


@figure("a4-modh-direct-sum", size=(2.8, 1.7), alt=ALT)
def direct_sum(c):
    for i, n in enumerate(N):
        y = -i * S
        c.label((-0.15, y + S / 2), str(n), pos="left", size="footnotesize", color="accent")
        for j, k in enumerate(K):
            x = j * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.5)
            c.label((x + S / 2, y + S / 2), str(CELLS[(n, k)]), pos="center", size="footnotesize", gap=0)
    for j, k in enumerate(K):
        c.label((j * S + S / 2, S + 0.12), str(k), pos="above", size="footnotesize", color="accent")
    c.label((-0.45, 0), "N", pos="left", size="footnotesize")
    c.label((3 * S / 2, S + 0.4), "K", pos="above", size="footnotesize")
