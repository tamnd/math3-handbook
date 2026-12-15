"""S18, Chapter 1, fig:dbl-opening (index.md).

(a) A chessboard. Square n (row by row from the top left) holds 2^(n-1) grains; the first 16 squares show their
counts and square 64 shows 2^63. The shade grows with the number of digits. (b) Bars of height 2^(n-1) for n = 1..10.
"""
from mhb.figlib import FULL, figure

counts = [2 ** (n - 1) for n in range(1, 65)]
assert counts[0] == 1 and counts[15] == 32768 and counts[63] == 2 ** 63
digits = [len(str(c)) for c in counts]
assert digits[0] == 1 and digits[63] == 19


def cell(n):
    """Lower left corner of square n (1..64): row r = (n-1)//8 from the top, column (n-1)%8."""
    r, c = divmod(n - 1, 8)
    return c, 7 - r


@figure("s18-dbl-opening", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.0), alt="Left: a chessboard of 8 by 8 squares. The first row shows 1, 2, 4, 8, 16, 32, 64, 128 grains, the second row 256 to 32768, and the last square shows 2 to the power 63; the squares get darker towards the end. Right: ten bars for the first ten squares, from 1 to 512 grains, each twice as tall as the one before.")
def opening(a, b):
    for n in range(1, 65):
        x, y = cell(n)
        k = 0.96 - 0.55 * (digits[n - 1] - 1) / 18
        a.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=k)
    for i in range(9):
        a.segment((i, 0), (i, 8), color="ink", width=0.4)
        a.segment((0, i), (8, i), color="ink", width=0.4)
    a.polygon([(0, 0), (8, 0), (8, 8), (0, 8)], color="ink", width=0.8)
    for n in range(1, 17):
        x, y = cell(n)
        a.text((x + 0.5, y + 0.5), str(counts[n - 1]), size="tiny" if n > 8 else "scriptsize")
    x, y = cell(64)
    a.label((x + 0.5, y + 0.5), "2^{63}", pos="center", size="scriptsize", color="white")
    a.caption = "the grains on the board"
    # panel (b) shares the aspect of (a), so one unit of height stands for 64 grains
    b.axes(0, 10.6, 0, 8.6, xlabel=r"\text{square}", ylabel=r"\text{grains}", xticks=list(range(1, 11)), yticks=[2, 4, 6, 8],
           yticklabels=["128", "256", "384", "512"])
    for n in range(1, 11):
        h = counts[n - 1] / 64
        b.region([(n - 0.35, 0), (n + 0.35, 0), (n + 0.35, h), (n - 0.35, h)], color="accent", k=0.55, edge="accent")
    b.caption = "squares 1 to 10"
