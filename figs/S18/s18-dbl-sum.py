"""S18, Chapter 1, fig:dbl-sum (01-dbl-chessboard.md).

Strips of length 1, 2, 4 and 8 laid end to end on top, and a strip of length 16 below. The top row has length
1 + 2 + 4 + 8 = 15, one unit short of 16.
"""
from mhb.figlib import FULL, figure

lengths = [1, 2, 4, 8]
starts = [sum(lengths[:i]) for i in range(len(lengths))]
assert sum(lengths) == 2 ** 4 - 1 and starts == [0, 1, 3, 7]
H, Y = 0.8, 1.4          # strip height, and the height of the top row


@figure("s18-dbl-sum", size=(FULL, 1.5), alt="Top: strips of length 1, 2, 4 and 8 placed end to end, with a gap of one unit at the end marked 1. Bottom: one strip of length 16. The four strips together are one unit shorter than the long strip.")
def sum_strips(c):
    for i, (x, w) in enumerate(zip(starts, lengths)):
        c.region([(x, Y), (x + w, Y), (x + w, Y + H), (x, Y + H)], color="series1", k=0.85 - 0.12 * i, edge="ink")
        c.label((x + w / 2, Y + H / 2), str(w), pos="center", size="small")
    c.path([(15, Y), (16, Y), (16, Y + H), (15, Y + H)], color="muted", dash="dashed", closed=True)
    c.label((15.5, Y + H / 2), "1", pos="center", size="small", color="muted")
    c.region([(0, 0), (16, 0), (16, H), (0, H)], color="series2", k=0.8, edge="ink")
    c.label((8, H / 2), "16", pos="center", size="small")
    c.brace((0, Y + H + 0.05), (15, Y + H + 0.05), "1 + 2 + 4 + 8 = 15", size="small")
