"""D6, Chapter 6, fig:rskc-game. The rows of cards after each of the cards 3, 1, 4, 1, 5, 9, 2, 6.

The program plays the game of Section 6.1: a card goes to the end of row 1, unless a card of the row is greater; then
it takes the place of the leftmost greater card, and that card goes into the next row by the same rule. This is row
insertion (def:rskc-row-insertion). The program checks after each card that the rows increase weakly, that the columns
increase strictly and that the shape is a partition. It checks the final rows 1 1 2 6 and 3 4 5 9, the recording
tableau 1 3 5 6 | 2 4 7 8, and that the longest weakly increasing subsequence of the word has length 4, the length of
row 1. It shades, in each panel, the cells whose card changed in that step.
"""

from mhb.figlib import FULL, figure, tint

WORD = [3, 1, 4, 1, 5, 9, 2, 6]


def insert(rows, x):
    """Row insertion; returns the new rows and the cells that changed, the new cell last."""
    rows = [list(r) for r in rows]
    path = []
    for r in range(len(rows) + 1):
        if r == len(rows):
            rows.append([x])
            path.append((r, 0))
            return rows, path
        row = rows[r]
        c = next((k for k, v in enumerate(row) if v > x), len(row))
        path.append((r, c))
        if c == len(row):
            row.append(x)
            return rows, path
        row[c], x = x, row[c]
    raise AssertionError("unreachable")


def semistandard(rows):
    shape_ok = all(len(rows[i]) >= len(rows[i + 1]) for i in range(len(rows) - 1))
    rows_ok = all(r[j] <= r[j + 1] for r in rows for j in range(len(r) - 1))
    cols_ok = all(rows[i][j] < rows[i + 1][j] for i in range(len(rows) - 1) for j in range(len(rows[i + 1])))
    return shape_ok and rows_ok and cols_ok


STEPS = []
rows, record = [], []
for k, card in enumerate(WORD, start=1):
    rows, path = insert(rows, card)
    assert semistandard(rows)
    r = path[-1][0]
    if r == len(record):
        record.append([])
    record[r].append(k)
    STEPS.append((card, rows, path))
assert rows == [[1, 1, 2, 6], [3, 4, 5, 9]]
assert record == [[1, 3, 5, 6], [2, 4, 7, 8]]

# the longest weakly increasing subsequence, by the lengths h(t) of those that end at position t
h = []
for t, v in enumerate(WORD):
    h.append(1 + max([h[s] for s in range(t) if WORD[s] <= v], default=0))
assert max(h) == 4 == len(rows[0])

B = 0.3                 # side of a cell
W = 5 * B               # width of a panel: four cells and a gap
H = 3.9 * B             # height of a panel: a title line, two rows and a gap
SHADE = tint("accent", 0.72)

ALT = ("Eight small panels in two rows of four, one after each card. The titles are card 3, card 1, card 4, card 1, "
       "card 5, card 9, card 2 and card 6. The panels show the rows 3; then 1 over 3; 1 4 over 3; 1 1 over 3 4; "
       "1 1 5 over 3 4; 1 1 5 9 over 3 4; 1 1 2 9 over 3 4 5; and 1 1 2 6 over 3 4 5 9. In each panel the cells "
       "whose card changed in that step are shaded.")


@figure("d6-rskc-game", size=(FULL, 2.2), alt=ALT)
def game(c):
    for k, (card, rows, path) in enumerate(STEPS):
        x0, y0 = (k % 4) * W, -(k // 4) * H
        c.text((x0 + 2 * B, y0 + 0.45 * B), f"card {card}", pos="center", size="small")
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                x, y = x0 + j * B, y0 - i * B
                fill = SHADE if (i, j) in path else None
                c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6, fill=fill)
                c.label((x + B / 2, y - B / 2), str(v), pos="center", size="small")
