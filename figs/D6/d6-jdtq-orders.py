"""D6, Chapter 7, fig:jdtq-orders. One skew tableau rectified in its two orders (thm:jdtq-rectification).

The skew tableau is T = . . 2 | . 1 | 3 4 of shape (3, 2, 2)/(2, 1). Its inner shape has the two corners (1, 2) and
(2, 1). The program finds all orders of slides by a search, and checks that there are exactly two: one starts with
(1, 2), the other with (2, 1). It draws each order as a row of four stages, with the inner corner of the next slide
shaded. It checks the middle stages of the caption, and that both orders end in 1 2 | 3 4, which is the insertion
tableau of the reading word 3 4 1 2.
"""

from mhb.figlib import FULL, figure, tint

T = [[0, 0, 2], [0, 1], [3, 4]]   # 0 marks a cell of the inner shape


def inner_corners(rows):
    mu = [sum(1 for v in r if v == 0) for r in rows]
    return [(i, mu[i] - 1) for i in range(len(mu)) if mu[i] > 0 and (i + 1 == len(mu) or mu[i + 1] < mu[i])]


def slide(rows, c):
    rows = [list(r) for r in rows]
    i, j = c
    rows[i][j] = None
    while True:
        right = rows[i][j + 1] if j + 1 < len(rows[i]) else None
        below = rows[i + 1][j] if i + 1 < len(rows) and j < len(rows[i + 1]) else None
        if right is None and below is None:
            break
        nxt = (i, j + 1) if right is not None and (below is None or right < below) else (i + 1, j)
        rows[i][j], rows[nxt[0]][nxt[1]] = rows[nxt[0]][nxt[1]], None
        i, j = nxt
    rows[i].pop()
    return [r for r in rows if r]


def orders(rows):
    cs = inner_corners(rows)
    if not cs:
        return [[(rows, None)]]
    return [[(rows, c)] + rest for c in cs for rest in orders(slide(rows, c))]


def insert(word):
    rows = []
    for x in word:
        for r in rows:
            k = next((k for k, v in enumerate(r) if v > x), None)
            if k is None:
                r.append(x)
                break
            r[k], x = x, r[k]
        else:
            rows.append([x])
    return rows


ORDERS = orders(T)
assert [o[0][1] for o in ORDERS] == [(0, 1), (1, 0)]
assert ORDERS[0][1][0] == [[0, 1, 2], [0, 4], [3]] and ORDERS[0][2][0] == [[0, 1, 2], [3, 4]]
assert ORDERS[1][1][0] == [[0, 0, 2], [1, 4], [3]] and ORDERS[1][2][0] == [[0, 2], [1, 4], [3]]
WORD = [v for r in reversed(T) for v in r if v]
assert WORD == [3, 4, 1, 2]
assert all(o[-1][0] == insert(WORD) == [[1, 2], [3, 4]] for o in ORDERS)

B = 0.24
GAP = 0.5
NEXT = tint("accent", 0.6)
INNER = tint("muted", 0.85)

ALT = ("Two rows of four small diagrams joined by arrows. Top row: rows (dot dot 2, dot 1, 3 4) with the cell (1,2) "
       "shaded; then (dot 1 2, dot 4, 3) with the cell (2,1) shaded; then (dot 1 2, 3 4) with the cell (1,1) shaded; "
       "then the tableau (1 2, 3 4). Bottom row: rows (dot dot 2, dot 1, 3 4) with the cell (2,1) shaded; then "
       "(dot dot 2, 1 4, 3) with the cell (1,2) shaded; then (dot 2, 1 4, 3) with the cell (1,1) shaded; then the "
       "tableau (1 2, 3 4).")


@figure("d6-jdtq-orders", size=(FULL, 1.9), alt=ALT)
def draw(c):
    for r, order in enumerate(ORDERS):
        y0 = -r * 4 * B
        for k, (rows, corner) in enumerate(order):
            x0 = k * (3 * B + GAP)
            for i, row in enumerate(rows):
                for j, v in enumerate(row):
                    xx, yy = x0 + j * B, y0 - i * B
                    fill = NEXT if (i, j) == corner else INNER if v == 0 else None
                    c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
                    text = r"\cdot" if v == 0 else str(v)
                    c.label((xx + B / 2, yy - B / 2), text, pos="center", size="small")
            if k < len(order) - 1:
                c.arrow((x0 + 3 * B + 0.08, y0 - 1.5 * B), (x0 + 3 * B + GAP - 0.08, y0 - 1.5 * B),
                        color="muted", width=0.6)
