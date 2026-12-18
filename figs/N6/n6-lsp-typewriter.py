"""N6, Chapter 8, fig:lsp-typewriter. The typewriter sequence.

The pieces of [0, 1] are listed as [0, 1/2], [1/2, 1], [0, 1/4], [1/4, 1/2], ..., as in P1. Piece number n has the
length 2^(-k) with 2^k <= n + 1 < 2^(k+1). The figure draws f_1 to f_14, the indicators of the halves, the quarters
and the eighths, one row for each n from the top, and the dashed line x = 0.3.

The program checks the lengths, that each generation covers [0, 1] once, and that 0.3 lies in exactly one piece of
each generation.
"""

from mhb.figlib import figure

PIECES = []
for k in (1, 2, 3):
    for j in range(2 ** k):
        PIECES.append((j / 2 ** k, (j + 1) / 2 ** k, k))
assert len(PIECES) == 14
for n, (a, b, k) in enumerate(PIECES, start=1):
    assert 2 ** k <= n + 1 < 2 ** (k + 1) and abs((b - a) - 2.0 ** -k) < 1e-12
for k in (1, 2, 3):
    gen = [(a, b) for a, b, kk in PIECES if kk == k]
    assert abs(sum(b - a for a, b in gen) - 1) < 1e-12
    assert sum(1 for a, b in gen if a <= 0.3 < b) == 1
X0 = 0.3
GAP = 0.32

ALT = ("Fourteen short rows, one above the other, each with a thin line from 0 to 1 and a thick piece on it. The first "
       "two rows hold the two halves of the interval, the next four the four quarters from left to right, and the "
       "last eight the eight eighths. A dashed vertical line at x = 0.3 crosses one thick piece in each group.")


@figure("n6-lsp-typewriter", size=(3.6, 2.6), aspect="auto", alt=ALT)
def typewriter(c):
    top = 14 * GAP
    for n, (a, b, k) in enumerate(PIECES, start=1):
        y = top - n * GAP
        c.path([(0, y), (1, y)], color="muted", width=0.4)
        c.path([(a, y), (b, y)], color="accent", width=2.2)
        if n in (1, 3, 7, 14):
            c.label((0, y), f"f_{{{n}}}", pos="left", size="scriptsize")
    c.path([(X0, top - 0.1), (X0, top - 14 * GAP - 0.15)], color="ink", width=0.6, dash="dashed")
    c.label((X0, top - 14 * GAP - 0.15), "0.3", pos="below", size="scriptsize")
    c.label((0, top - 14 * GAP - 0.15), "0", pos="below", size="scriptsize")
    c.label((1, top - 14 * GAP - 0.15), "1", pos="below", size="scriptsize")
