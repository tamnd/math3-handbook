"""D6, Chapter 7, fig:jdtq-product. A product of tableaux in three ways (prop:jdtq-product).

T = 1 2 2 | 3 and U = 1 3 | 2. The program builds the skew tableau T * U, with U in the first two rows moved right by
three columns and T below. It checks that its reading word is w(T) w(U) = 3 1 2 2 2 1 3. It rectifies T * U by slides
into the first inner corner from the top, and it inserts the letters 2, 1, 3 of w(U) into T one after another. It
checks that both give 1 1 2 2 3 | 2 | 3, which is also the insertion tableau of the word, and it marks the cell that
each insertion adds.
"""

from mhb.figlib import FULL, figure, tint

T = [[1, 2, 2], [3]]
U = [[1, 3], [2]]


def insert_one(rows, x):
    rows = [list(r) for r in rows]
    for i, r in enumerate(rows):
        k = next((k for k, v in enumerate(r) if v > x), None)
        if k is None:
            r.append(x)
            return rows, (i, len(r) - 1)
        r[k], x = x, r[k]
    rows.append([x])
    return rows, (len(rows) - 1, 0)


def insert(word):
    rows = []
    for x in word:
        rows, _ = insert_one(rows, x)
    return rows


def reading(rows):
    return [v for r in reversed(rows) for v in r if v]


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


def rectify(rows):
    while True:
        mu = [sum(1 for v in r if v == 0) for r in rows]
        cs = [(i, mu[i] - 1) for i in range(len(mu)) if mu[i] > 0 and (i + 1 == len(mu) or mu[i + 1] < mu[i])]
        if not cs:
            return rows
        rows = slide(rows, cs[0])


L1 = len(T[0])
SKEW = [[0] * L1 + r for r in U] + [list(r) for r in T]
assert SKEW == [[0, 0, 0, 1, 3], [0, 0, 0, 2], [1, 2, 2], [3]]
WORD = reading(SKEW)
assert WORD == reading(T) + reading(U) == [3, 1, 2, 2, 2, 1, 3]
RESULT = insert(WORD)
assert RESULT == [[1, 1, 2, 2, 3], [2], [3]] and rectify(SKEW) == RESULT
CHAIN, cur = [(T, None)], T
for x in reading(U):
    cur, new = insert_one(cur, x)
    CHAIN.append((cur, new))
assert [t for t, _ in CHAIN[1:]] == [[[1, 2, 2, 2], [3]], [[1, 1, 2, 2], [2], [3]], RESULT]

B = 0.2
NEW = tint("accent", 0.6)
INNER = tint("muted", 0.85)

ALT = ("Top row: the skew tableau with rows dot dot dot 1 3, dot dot dot 2, 1 2 2 and 3, with the dots shaded light, "
       "then an arrow labeled Rect to the tableau with rows 1 1 2 2 3, 2 and 3. Bottom row: the tableau 1 2 2 | 3, then "
       "arrows labeled with the inserted letters 2, 1 and 3 to the tableaux 1 2 2 2 | 3, 1 1 2 2 | 2 | 3 and "
       "1 1 2 2 3 | 2 | 3, each with the added cell shaded.")


def tableau(c, rows, x0, y0, mark=None):
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            xx, yy = x0 + j * B, y0 - i * B
            fill = NEW if (i, j) == mark else INNER if v == 0 else None
            c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
            c.label((xx + B / 2, yy - B / 2), r"\cdot" if v == 0 else str(v), pos="center", size="small")


def link(c, x0, x1, y, text):
    c.arrow((x0 + 0.06, y), (x1 - 0.06, y), color="muted", width=0.6)
    c.label(((x0 + x1) / 2, y + 0.1), text, pos="center", size="small")


@figure("d6-jdtq-product", size=(FULL, 2.1), alt=ALT)
def draw(c):
    tableau(c, SKEW, 0, 0)
    link(c, 5 * B, 5 * B + 0.6, -2 * B, r"\operatorname{Rect}")
    tableau(c, RESULT, 5 * B + 0.6, -0.5 * B)
    y0, x = -5 * B, 0.0
    for k, (rows, new) in enumerate(CHAIN):
        tableau(c, rows, x, y0, new)
        x += max(len(r) for r in rows) * B
        if k + 1 < len(CHAIN):
            link(c, x, x + 0.45, y0 - B, r"\leftarrow " + str(reading(U)[k]))
            x += 0.45
