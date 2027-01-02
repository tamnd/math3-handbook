"""D6, Chapter 7, fig:jdtq-word. The pieces of a vertical move (prop:jdtq-slide-knuth).

Two rows i and i + 1 of a filling with an empty cell. Row i is . . 1 2 _ 4 5 6 and row i + 1 is . 1 2 3 3 5 6, where
a dot marks a cell of the inner shape and _ the empty cell. The program checks that the filling is ordered, that the
forward rule moves the lower entry x = 3 up (since 3 <= 4), and it cuts the rows into the pieces u, v, v' and y', y,
x, z of the proof. It inserts the word y x z u v and checks that the result is the tableau u x v | y z, whose reading
word is y z u x v. It also checks the two words of the rows in the caption.
"""

from mhb.figlib import FULL, figure, tint

UP = [0, 0, 1, 2, None, 4, 5, 6]      # 0: a cell of the inner shape, None: the empty cell
LOW = [0, 1, 2, 3, 3, 5, 6]
J = UP.index(None)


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


filled_up = [v for v in UP if v]
filled_low = [v for v in LOW if v]
assert filled_up == sorted(filled_up) and filled_low == sorted(filled_low)
assert all(LOW[k] > UP[k] for k in range(len(LOW)) if UP[k] and LOW[k])
assert LOW[J] <= UP[J + 1]                      # the lower entry moves
R = len(LOW) - 1 - J
U = [v for v in UP[:J] if v]
V, VP = UP[J + 1:J + 1 + R], UP[J + 1 + R:]
P_ = len(U)
YP = [v for v in LOW[:J - P_] if v]
Y, X, Z = LOW[J - P_:J], LOW[J], LOW[J + 1:]
assert (U, V, VP, YP, Y, X, Z) == ([1, 2], [4, 5], [6], [1], [2, 3], 3, [5, 6])
assert insert(Y + [X] + Z + U + V) == [U + [X] + V, Y + Z]
BEFORE = YP + Y + [X] + Z + U + V + VP
AFTER = YP + Y + Z + U + [X] + V + VP
assert BEFORE == [1, 2, 3, 3, 5, 6, 1, 2, 4, 5, 6] and AFTER == [1, 2, 3, 5, 6, 1, 2, 3, 4, 5, 6]

B = 0.27
SHIFT = 8 * B + 0.6
HOLE = tint("accent", 0.6)
INNER = tint("muted", 0.85)

ALT = ("Two copies of two rows of cells. Left, before the move: the upper row is dot, dot, 1, 2, an empty shaded "
       "cell, 4, 5, 6, with the labels u over 1 2, v over 4 5 and v prime over 6. The lower row is dot, 1, 2, 3, 3, "
       "5, 6, with the labels y prime under 1, y under 2 3, x under the 3 below the empty cell and z under 5 6. An "
       "arrow shows the 3 moving up. Right, after the move: the upper row is dot, dot, 1, 2, 3, 4, 5, 6 and the lower "
       "row is dot, 1, 2, 3, an empty shaded cell, 5, 6.")


def groups():
    up = [("u", J - P_, J), ("v", J + 1, J + 1 + R), ("v'", J + 1 + R, len(UP))]
    low = [("y'", J - P_ - len(YP), J - P_), ("y", J - P_, J), ("x", J, J + 1), ("z", J + 1, len(LOW))]
    return up, low


@figure("d6-jdtq-word", size=(FULL, 1.3), alt=ALT)
def draw(c):
    rows_before = [UP, LOW]
    rows_after = [UP[:J] + [X] + UP[J + 1:], LOW[:J] + [None] + LOW[J + 1:]]
    for k, rows in enumerate((rows_before, rows_after)):
        x0 = k * SHIFT
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                xx, yy = x0 + j * B, -i * B
                fill = HOLE if v is None else INNER if v == 0 else None
                c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
                if v is not None:
                    c.label((xx + B / 2, yy - B / 2), r"\cdot" if v == 0 else str(v), pos="center", size="small")
        if k == 0:
            up, low = groups()
            for name, a, b in up:
                c.label((x0 + (a + b) * B / 2, 0.22), name, pos="center", size="small")
            for name, a, b in low:
                c.label((x0 + (a + b) * B / 2, -2 * B - 0.22), name, pos="center", size="small")
            c.arrow((x0 + (J + 0.5) * B, -1.35 * B), (x0 + (J + 0.5) * B, -0.65 * B), width=0.5)
    c.arrow((8 * B + 0.1, -B), (SHIFT - 0.1, -B), color="muted", width=0.6)
