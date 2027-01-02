"""D6, Chapter 7, fig:jdtq-puzzle. One forward slide, move by move (def:jdtq-slide).

The skew tableau is . 1 3 4 | 2 2 5 | 3 6, with the inner shape (1). The program does the forward slide into (1, 1)
by the rule of the chapter: the smaller of the right and lower neighbors moves into the empty cell, and the lower one
if they are equal. It draws the filling with the empty cell after each move, with an arrow from the entry that moves
next, and the tableau at the end. It checks that the moves are 1 from the right, 2 from below and 5 from the right,
that the last empty cell is a corner of the outer shape, and that the result is the semistandard tableau
1 2 3 4 | 2 5 | 3 6.
"""

from mhb.figlib import FULL, figure, tint

T = [[0, 1, 3, 4], [2, 2, 5], [3, 6]]   # 0 marks a cell of the inner shape


def slide(rows, c):
    rows = [list(r) for r in rows]
    i, j = c
    rows[i][j] = None                       # None marks the empty cell
    stages = [([list(r) for r in rows], (i, j), None)]
    while True:
        right = rows[i][j + 1] if j + 1 < len(rows[i]) else None
        below = rows[i + 1][j] if i + 1 < len(rows) and j < len(rows[i + 1]) else None
        if right is None and below is None:
            break
        if right is not None and (below is None or right < below):
            move = (i, j + 1)
        else:
            move = (i + 1, j)
        stages[-1] = (stages[-1][0], stages[-1][1], move)
        rows[i][j], rows[move[0]][move[1]] = rows[move[0]][move[1]], None
        i, j = move
        stages.append(([list(r) for r in rows], (i, j), None))
    assert all(len(r) <= len(rows[i]) for r in rows[i + 1:]) and j == len(rows[i]) - 1
    rows[i].pop()
    return [r for r in rows if r], stages


def semistandard(rows):
    shape_ok = all(len(rows[i]) >= len(rows[i + 1]) for i in range(len(rows) - 1))
    rows_ok = all(r[j] <= r[j + 1] for r in rows for j in range(len(r) - 1))
    cols_ok = all(rows[i][j] < rows[i + 1][j] for i in range(len(rows) - 1) for j in range(len(rows[i + 1])))
    return shape_ok and rows_ok and cols_ok


RESULT, STAGES = slide(T, (0, 0))
assert [s[2] for s in STAGES] == [(0, 1), (1, 1), (1, 2), None]
assert RESULT == [[1, 2, 3, 4], [2, 5], [3, 6]] and semistandard(RESULT)

B = 0.24
GAP = 0.36
WIDTH = 4 * B
HOLE = tint("accent", 0.6)

ALT = ("Five small diagrams from left to right, joined by arrows. The first four show the filling with one shaded "
       "empty cell: at (1,1) with rows (empty) 1 3 4, 2 2 5, 3 6; then at (1,2) with rows 1 (empty) 3 4, 2 2 5, 3 6; "
       "then at (2,2) with rows 1 2 3 4, 2 (empty) 5, 3 6; then at (2,3) with rows 1 2 3 4, 2 5 (empty), 3 6. In each "
       "of the first three a short arrow goes from the entry that moves to the empty cell. The fifth diagram is the "
       "tableau with rows 1 2 3 4, 2 5 and 3 6.")


@figure("d6-jdtq-puzzle", size=(FULL, 1.1), alt=ALT)
def puzzle(c):
    panels = [(rows, hole, move) for rows, hole, move in STAGES] + [(RESULT, None, None)]
    for k, (rows, hole, move) in enumerate(panels):
        x0 = k * (WIDTH + GAP)
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                xx, yy = x0 + j * B, -i * B
                fill = HOLE if (i, j) == hole else None
                c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
                if v is not None:
                    c.label((xx + B / 2, yy - B / 2), str(v), pos="center", size="small")
        if move is not None:
            (hi, hj), (mi, mj) = hole, move
            p = (x0 + mj * B + B / 2, -mi * B - B / 2)
            q = (x0 + hj * B + B / 2, -hi * B - B / 2)
            c.arrow((p[0] + 0.3 * (q[0] - p[0]) + 0.08 * (mi - hi), p[1] + 0.3 * (q[1] - p[1]) + 0.08 * (mj - hj)),
                    (q[0] - 0.25 * (q[0] - p[0]) + 0.08 * (mi - hi), q[1] - 0.25 * (q[1] - p[1]) + 0.08 * (mj - hj)),
                    width=0.5)
        if k < len(panels) - 1:
            c.arrow((x0 + WIDTH + 0.06, -1.5 * B), (x0 + WIDTH + GAP - 0.06, -1.5 * B), color="muted", width=0.6)
