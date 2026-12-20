"""F5, Chapter 13, fig:mrdp-congruence. The residues of x_n(3) and x_n(8) modulo 5 for n <= 23.

The rows come from residues, the mirror of Residues in pell.go. The program checks that the two rows agree, as part
2 of prop:mrdp-congruences says for 3 = 8 modulo 5, and that both repeat the block 1, 3, 2, 4, 2, 3 of length 6. The
blocks are shaded in turn.
"""
from f5mrdp import residues

from mhb.figlib import FULL, figure, tint

N, Q = 24, 5
ROWS = [(3, residues(3, Q, N)), (8, residues(8, Q, N))]
BLOCK = [1, 3, 2, 4, 2, 3]
assert ROWS[0][1] == ROWS[1][1] == BLOCK * (N // len(BLOCK))
assert min(p for p in range(1, N) if all(ROWS[0][1][i] == ROWS[0][1][i % p] for i in range(N))) == 6

ALT = ("Three rows of 24 cells. Top: n from 0 to 23. Middle: x_n(3) modulo 5. Bottom: x_n(8) modulo 5. The two "
       "lower rows are the same, 1, 3, 2, 4, 2, 3 repeated four times, the blocks shaded in turn.")

W, H = 0.42, 0.38


@figure("f5-mrdp-congruence", size=(FULL, 1.1), alt=ALT)
def congruence(c):
    c.label((-0.1, H / 2), "n", pos="left", size="scriptsize")
    for k, (a, row) in enumerate(ROWS):
        y = -(k + 1) * H
        c.label((-0.1, y + H / 2), rf"x_n({a}) \bmod {Q}", pos="left", size="scriptsize")
        for n, r in enumerate(row):
            fill = tint("accent", 0.75) if (n // len(BLOCK)) % 2 == 0 else tint("accent", 0.9)
            c.path([(n * W, y), ((n + 1) * W, y), ((n + 1) * W, y + H), (n * W, y + H)], closed=True,
                   color="muted", width=0.3, fill=fill)
            c.label(((n + 0.5) * W, y + H / 2), str(r), pos="center", size="scriptsize")
    for n in range(N):
        c.label(((n + 0.5) * W, H / 2), str(n), pos="center", size="scriptsize", color="muted")
