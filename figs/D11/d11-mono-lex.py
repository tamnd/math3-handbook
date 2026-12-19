"""D11, Chapter 3, fig:mono-lex. A decreasing chain of pairs in the lexicographic order, drawn in the grid.

The method: the program checks that each pair of the chain is smaller than the one before in the lexicographic
order of pairs of natural numbers, and that the second entry may grow when the first one falls, as from (3, 0) to
(2, 7).
"""

from mhb.figlib import FULL, figure, tint

CHAIN = [(3, 2), (3, 0), (2, 7), (2, 1), (1, 8), (1, 3), (0, 5), (0, 0)]
assert all(CHAIN[k + 1] < CHAIN[k] for k in range(len(CHAIN) - 1))  # tuples compare lexicographically
assert any(CHAIN[k + 1][1] > CHAIN[k][1] for k in range(len(CHAIN) - 1))

ALT = ("A grid of points with the first entry a from 0 to 4 across and the second entry b from 0 to 8 up. Arrows "
       "join the pairs (3, 2), (3, 0), (2, 7), (2, 1), (1, 8), (1, 3), (0, 5) and (0, 0) in this order: down inside a "
       "column, then a jump to the column on the left, to any height.")

DX, DY = 0.75, 0.22


@figure("d11-mono-lex", size=(FULL, 2.4), alt=ALT)
def lex(c):
    for a in range(5):
        for b in range(9):
            c.point((a * DX, b * DY), color="light", r=1.2)
        c.label((a * DX, -0.1), str(a), pos="below", size="footnotesize", gap=1)
    for b in (0, 4, 8):
        c.label((-0.15, b * DY), str(b), pos="left", size="footnotesize", gap=1)
    c.label((2 * DX, -0.5), "a", pos="center", size="footnotesize")
    c.label((-0.6, 4 * DY), "b", pos="center", size="footnotesize")
    pts = [(a * DX, b * DY) for a, b in CHAIN]
    for k in range(len(pts) - 1):
        c.arrow(pts[k], pts[k + 1], color="accent", width=0.8)
    for (a, b), p in zip(CHAIN, pts):
        c.point(p, color="accent", r=2.0)
        c.label(p, rf"({a}, {b})", pos="above right" if (a, b) == (0, 5) else "right", size="scriptsize", gap=3)
