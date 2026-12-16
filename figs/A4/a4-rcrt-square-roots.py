"""A4, Chapter 7, fig:rcrt-square-roots. The four square roots of 1 in Z/15.

In the grid of Z/3 x Z/5, an element u has u^2 = 1 exactly when its remainder modulo 3 is 1 or 2 and its remainder
modulo 5 is 1 or 4, the square roots of 1 in the fields F_3 and F_5. So there are 2 x 2 = 4 of them: 1, 4, 11 and 14.
The program lists the u with u^2 = 1 mod 15 and checks that they sit in the rows 1, 2 and the columns 1, 4.
"""

from mhb.figlib import WIDE, figure, tint

M, N = 3, 5
CELL = {(k % M, k % N): k for k in range(M * N)}
ROOTS = [u for u in range(M * N) if u * u % 15 == 1]
assert ROOTS == [1, 4, 11, 14]
assert {(u % M, u % N) for u in ROOTS} == {(r, s) for r in (1, 2) for s in (1, 4)}

ALT = ("The grid of Z/15 with 3 rows for the remainders modulo 3 and 5 columns for the remainders modulo 5, as in the "
       "opening figure. The cells of 1, 4, 11 and 14 are shaded. They lie at the crossings of the rows 1 and 2 with "
       "the columns 1 and 4.")

S = 0.6


@figure("a4-rcrt-square-roots", size=(WIDE, 2.0), alt=ALT)
def square_roots(c):
    for (r, col), k in CELL.items():
        x, y = col * S, -r * S
        shade = tint("accent", 0.55) if k in ROOTS else None
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4, fill=shade)
        c.label((x + S / 2, y + S / 2), str(k), pos="center", size="footnotesize", gap=0)
    for col in range(N):
        c.label((col * S + S / 2, S + 0.05), str(col), pos="above", size="scriptsize", color="muted")
    for r in range(M):
        c.label((-0.08, -r * S + S / 2), str(r), pos="left", size="scriptsize", color="muted")
    c.label((N * S / 2, S + 0.38), r"u \bmod 5", pos="above", size="footnotesize")
    c.label((-0.45, -S / 2), r"u \bmod 3", pos="left", size="footnotesize")
