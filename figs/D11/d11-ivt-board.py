"""D11, Chapter 2, fig:ivt-board. The numbers 1 to 10 on a board, replaced two at a time by their difference.

Each row is the board after one more move; the two numbers that the next move erases are shaded, and the sum of the
board is written at the end of the row. The method: the program makes the moves, checks that each new number is the
difference of the two erased ones, and checks that the sum stays odd while it falls from 55.
"""

from mhb.figlib import FULL, figure, tint

PAIRS = [(10, 1), (9, 2), (8, 3), (7, 4)]
board = list(range(1, 11))
ROWS, MARK = [list(board)], []
for a, b in PAIRS:
    MARK.append((board.index(a), board.index(b)))
    board.remove(a)
    board.remove(b)
    board.append(abs(a - b))
    ROWS.append(list(board))
SUMS = [sum(r) for r in ROWS]
assert SUMS == [55, 53, 49, 43, 35]
assert all(s % 2 == 1 for s in SUMS)
assert ROWS[-1] == [5, 6, 9, 7, 5, 3]

S = 0.36
ALT = ("Five rows of boxes. The first row holds the numbers 1 to 10 with sum 55. Each later row has one box less: "
       "two numbers are erased and their difference is written at the end. The erased pair of each row is shaded. "
       "The sums at the end of the rows are all odd.")


@figure("d11-ivt-board", size=(FULL, 1.9), alt=ALT)
def board_fig(c):
    for r, row in enumerate(ROWS):
        y = -r * (S + 0.12)
        nxt = PAIRS[r] if r < len(PAIRS) else ()
        hot = MARK[r] if r < len(MARK) else ()
        for k, v in enumerate(row):
            x = k * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="ink", width=0.5,
                      fill=tint("accent", 0.65) if k in hot else "white")
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize")
        c.label((10 * S + 0.3, y + S / 2), rf"\text{{sum }} {SUMS[r]}", pos="right", size="footnotesize")
        if nxt:
            c.label((10 * S + 1.6, y + S / 2), rf"{nxt[0]}, {nxt[1]} \mapsto {abs(nxt[0] - nxt[1])}", pos="right",
                    size="footnotesize", color="accent")
