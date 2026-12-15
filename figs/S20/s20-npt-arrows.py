"""S20, Chapter 1, fig:npt-arrows (01-npt-lists.md).

The sequence of the squares as a rule from positions to terms. The top row holds the positions 1 to 6, the bottom
row the terms n^2, and an arrow joins each position to its term.
"""
from mhb.figlib import FULL, figure

pos = list(range(1, 7))
terms = [n * n for n in pos]
assert terms == [1, 4, 9, 16, 25, 36]
DX = 1.6


@figure("s20-npt-arrows", size=(FULL * 0.8, 1.3), alt="Two rows of numbers. The top row, the positions, is 1, 2, 3, 4, 5, 6, followed by dots. The bottom row, the terms, is 1, 4, 9, 16, 25, 36, followed by dots. An arrow goes down from each position to the term below it.")
def arrows(c):
    for i, (n, t) in enumerate(zip(pos, terms)):
        x = i * DX
        c.label((x, 1.6), str(n), pos="center")
        c.label((x, 0), str(t), pos="center", color="accent")
        c.arrow((x, 1.3), (x, 0.32), color="muted")
    c.label((6 * DX - 0.4, 1.6), r"\dots", pos="center")
    c.label((6 * DX - 0.4, 0), r"\dots", pos="center", color="accent")
    c.text((-0.8, 1.6), "position $n$", pos="left", size="footnotesize")
    c.text((-0.8, 0), "term $a_n$", pos="left", size="footnotesize")
