"""D11, Chapter 7, fig:bij-franklin. Franklin's move on the partition 8 + 7 + 6 + 3 + 2 into distinct parts.

The base b is the smallest part, the bottom row. The slope s is the number of rows, from the top, whose lengths go
down by exactly 1 each time; their last cells form a diagonal. Here b = 2 and s = 3. Since b <= s, the move takes the
base away and adds one cell to each of the top b rows: the image is 9 + 8 + 6 + 3, with b = 3 and s = 2. Since b > s
there, the move back takes the slope away and makes it a new bottom row. The method: the program defines the move,
checks that it sends the left diagram to the right one and back, and checks for all n <= 30 that the move is an
involution on the partitions into distinct parts outside the two exceptional shapes, that it changes the number of
parts by one, and that the exceptional shapes are those of the pentagonal numbers k(3k - 1)/2 and k(3k + 1)/2.
"""

from mhb.figlib import FULL, figure, tint


def base(p):
    return p[-1]


def slope(p):
    s = 1
    while s < len(p) and p[s] == p[0] - s:
        s += 1
    return s


def exceptional(p):
    r, b, s = len(p), base(p), slope(p)
    return s == r and b in (s, s + 1)


def move(p):
    b, s = base(p), slope(p)
    if b <= s:
        return tuple(sorted([x + 1 if i < b else x for i, x in enumerate(p[:-1])], reverse=True))
    return tuple([x - 1 if i < s else x for i, x in enumerate(p)] + [s])


def distinct(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
        return
    for q in range(min(n, top), 0, -1):
        for rest in distinct(n - q, q - 1):
            yield (q,) + rest


LEFT = (8, 7, 6, 3, 2)
RIGHT = move(LEFT)
assert (base(LEFT), slope(LEFT)) == (2, 3) and RIGHT == (9, 8, 6, 3) and (base(RIGHT), slope(RIGHT)) == (3, 2)
assert move(RIGHT) == LEFT
PENT = {k * (3 * k - 1) // 2 for k in range(1, 6)} | {k * (3 * k + 1) // 2 for k in range(1, 6)}
for n in range(1, 31):
    ex = [p for p in distinct(n) if exceptional(p)]
    assert len(ex) == (1 if n in PENT else 0)
    for p in distinct(n):
        if exceptional(p):
            continue
        q = move(p)
        assert sum(q) == n and len(set(q)) == len(q) and not exceptional(q) and move(q) == p
        assert abs(len(q) - len(p)) == 1

ALT = ("Two diagrams of rows of cells. Left: rows 8, 7, 6, 3, 2. The last cells of the rows 8, 7 and 6 form a "
       "diagonal, the slope, outlined in blue; the bottom row of 2 cells, the base, is orange. Right: rows 9, 8, 6, 3. "
       "The two orange cells now sit at the ends of the top two rows, and they form the new slope; the base is the "
       "row of 3.")
S = 0.24
BLUE = "series1"


@figure("d11-bij-franklin", size=(FULL, 1.7), panels=2, alt=ALT)
def franklin(left, right):
    def diagram(c, p, orange, blue):
        for i, x in enumerate(p):
            for j in range(x):
                y = -i * S
                c.polygon([(j * S, y), (j * S + S, y), (j * S + S, y + S), (j * S, y + S)], color=tint("ink", 0.4),
                          width=0.3, fill=tint("series2", 0.55) if (i, j) in orange else tint("ink", 0.9))
                if (i, j) in blue:
                    c.polygon([(j * S + 0.03, y + 0.03), (j * S + S - 0.03, y + 0.03), (j * S + S - 0.03, y + S - 0.03),
                               (j * S + 0.03, y + S - 0.03)], color=BLUE, width=1.1)
            c.label((x * S + 0.08, -i * S + S / 2), str(x), pos="right", size="scriptsize")
    s = slope(LEFT)
    diagram(left, LEFT, {(len(LEFT) - 1, j) for j in range(base(LEFT))}, {(i, LEFT[i] - 1) for i in range(s)})
    left.label((0, -len(LEFT) * S - 0.05), r"b = 2,\ s = 3", pos="below right", size="scriptsize")
    diagram(right, RIGHT, {(i, RIGHT[i] - 1) for i in range(base(LEFT))}, set())
    right.label((0, -len(LEFT) * S - 0.05), r"b = 3,\ s = 2", pos="below right", size="scriptsize")
