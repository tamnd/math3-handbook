"""A4, Chapter 7, fig:rcrt-opening. The ring Z/15 laid out by the remainders modulo 3 and modulo 5.

The class of k goes in row k mod 3 and column k mod 5. Each of the 15 cells gets exactly one class, so the map
k -> (k mod 3, k mod 5) is a bijection from Z/15 onto Z/3 x Z/5. The cells of 10 and 6, at (1, 0) and (0, 1), are
shaded: they are the idempotents of the proof of the theorem, and their sum is 1. The program fills the grid, checks
that the map is a bijection that respects sums and products, and checks that 10 and 6 are idempotents with sum 1.
"""

from mhb.figlib import WIDE, figure, tint

M, N = 3, 5
CELL = {(k % M, k % N): k for k in range(M * N)}
assert len(CELL) == M * N
for a in range(M * N):
    for b in range(M * N):
        s, p = (a + b) % 15, (a * b) % 15
        assert (s % M, s % N) == ((a % M + b % M) % M, (a % N + b % N) % N)
        assert (p % M, p % N) == ((a % M) * (b % M) % M, (a % N) * (b % N) % N)
E1, E2 = CELL[(1, 0)], CELL[(0, 1)]
assert (E1, E2) == (10, 6) and E1 * E1 % 15 == E1 and E2 * E2 % 15 == E2 and (E1 + E2) % 15 == 1

ALT = ("A grid of 3 rows, labelled 0, 1, 2 for the remainder modulo 3, and 5 columns, labelled 0 to 4 for the "
       "remainder modulo 5. Each cell holds the number from 0 to 14 with these remainders. Row 0 reads 0, 6, 12, 3, 9; "
       "row 1 reads 10, 1, 7, 13, 4; row 2 reads 5, 11, 2, 8, 14. The cells of 10, at row 1 and column 0, and of 6, at "
       "row 0 and column 1, are shaded.")

S = 0.6


@figure("a4-rcrt-opening", size=(WIDE, 2.0), alt=ALT)
def opening(c):
    for (r, col), k in CELL.items():
        x, y = col * S, -r * S
        shade = tint("accent", 0.55) if k in (E1, E2) else None
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4, fill=shade)
        c.label((x + S / 2, y + S / 2), str(k), pos="center", size="footnotesize", gap=0)
    for col in range(N):
        c.label((col * S + S / 2, S + 0.05), str(col), pos="above", size="scriptsize", color="muted")
    for r in range(M):
        c.label((-0.08, -r * S + S / 2), str(r), pos="left", size="scriptsize", color="muted")
    c.label((N * S / 2, S + 0.38), r"k \bmod 5", pos="above", size="footnotesize")
    c.label((-0.45, -S / 2), r"k \bmod 3", pos="left", size="footnotesize")
