"""D6, Chapter 7, fig:jdtq-evacuation. Evacuation by slides (thm:jdtq-evacuation).

T = 1 1 2 4 | 2 3 and m = 4. The program computes T_0 = T and T_j = Rect(T_{j-1} with the letters j deleted) for
j = 1, ..., 4, by slides into the first inner corner from the top. The cells of T_{j-1} that are not in T_j get the
entry m + 1 - j. It checks that the result is 1 2 3 4 | 3 4, that it is the insertion tableau of w(T)^* = 1 3 4 4 2 3,
and that T_j is also the rectification of T with all letters at most j deleted.
"""

from mhb.figlib import FULL, figure, tint

M = 4
T = [[1, 1, 2, 4], [2, 3]]


def insert_one(rows, x):
    rows = [list(r) for r in rows]
    for r in rows:
        k = next((k for k, v in enumerate(r) if v > x), None)
        if k is None:
            r.append(x)
            return rows
        r[k], x = x, r[k]
    rows.append([x])
    return rows


def insert(word):
    rows = []
    for x in word:
        rows = insert_one(rows, x)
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
    rows = [r for r in rows if r]
    while True:
        mu = [sum(1 for v in r if v == 0) for r in rows]
        cs = [(i, mu[i] - 1) for i in range(len(mu)) if mu[i] > 0 and (i + 1 == len(mu) or mu[i + 1] < mu[i])]
        if not cs:
            return rows
        rows = slide(rows, cs[0])


def delete_small(rows, j):
    return [[0 if v <= j else v for v in r] for r in rows]


def shape(rows):
    return [len(r) for r in rows]


CHAIN = [T]
EV = [[None] * len(r) for r in T]
STEPS = [[r[:] for r in EV]]
for j in range(1, M + 1):
    prev = CHAIN[-1]
    cur = rectify(delete_small(prev, j))
    assert cur == rectify(delete_small(T, j))
    for i, r in enumerate(prev):
        for c in range(len(r)):
            if i >= len(cur) or c >= len(cur[i]):
                EV[i][c] = M + 1 - j
    CHAIN.append(cur)
    STEPS.append([r[:] for r in EV])

assert CHAIN == [T, [[2, 2, 4], [3]], [[3, 4]], [[4]], []]
assert [shape(t) for t in CHAIN] == [[4, 2], [3, 1], [2], [1], []]
WORD = reading(T)
STAR = [M + 1 - a for a in reversed(WORD)]
assert WORD == [2, 3, 1, 1, 2, 4] and STAR == [1, 3, 4, 4, 2, 3]
assert EV == insert(STAR) == [[1, 2, 3, 4], [3, 4]]

B = 0.18
GAP = 0.42
NEW = tint("accent", 0.6)

ALT = ("Top row: the tableaux 1 1 2 4 | 2 3, then 2 2 4 | 3, then 3 4, then 4, then the empty tableau, joined by "
       "arrows labeled delete 1, delete 2, delete 3 and delete 4. Bottom row: five copies of the shape with rows of "
       "lengths 4 and 2. The first is empty. The next ones receive 4 in the cells (1,4) and (2,2), then 3 in (1,3) "
       "and (2,1), then 2 in (1,2), then 1 in (1,1), with the new cells shaded. The last one is 1 2 3 4 | 3 4.")


def tableau(c, rows, x0, y0, new=()):
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            xx, yy = x0 + j * B, y0 - i * B
            fill = NEW if (i, j) in new else None
            c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
            if v is not None:
                c.label((xx + B / 2, yy - B / 2), str(v), pos="center", size="small")


def link(c, x0, x1, y, text):
    c.arrow((x0 + 0.05, y), (x1 - 0.05, y), color="muted", width=0.6)
    if text:
        c.label(((x0 + x1) / 2, y + 0.1), text, pos="center", size="small")


@figure("d6-jdtq-evacuation", size=(FULL, 1.5), alt=ALT)
def draw(c):
    slot = len(T[0]) * B
    for k in range(M + 1):
        x = k * (slot + GAP)
        rows = CHAIN[k]
        if rows:
            tableau(c, rows, x, 0)
        else:
            c.label((x + B / 2, -B / 2), r"\varnothing", pos="center", size="small")
        new = set()
        if k > 0:
            new = {(i, j) for i, r in enumerate(STEPS[k]) for j, v in enumerate(r) if v == M + 1 - k}
        tableau(c, STEPS[k], x, -3.2 * B, new)
        if k < M:
            link(c, x + slot, x + slot + GAP, -B / 2, r"\text{del } " + str(k + 1))
            link(c, x + slot, x + slot + GAP, -4.2 * B, "")
