"""A15, Chapter 1, fig:prim-two-minimal. The left and the right translations of A_5 by a subgroup of order 5.

The program puts the 60 elements of A_5 into a table whose rows are the cosets xP. The first two rows are the normalizer of P, and
each other row starts with p^k x, so that the sets Py for these rows are columns. All of this is checked."""

from itertools import permutations

from mhb.figlib import FULL, figure


def mul(g, h):
    return tuple(g[i] for i in h)


def even(g):
    return sum(g[i] > g[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0


A5 = sorted(g for g in permutations(range(5)) if even(g))
Q = (1, 2, 3, 4, 0)
P = [tuple(range(5))]
for _ in range(4):
    P.append(mul(P[-1], Q))
assert len(A5) == 60 and len(set(P)) == 5


def norm(x):
    return {mul(x, p) for p in P} == {mul(p, x) for p in P}


TABLE, used = [], set()
for x in [P[0]] + [g for g in A5 if norm(g)] + A5:
    if x not in used:
        for k in range(1 if norm(x) else 5):
            row = [mul(mul(P[k], x), p) for p in P]
            TABLE.append(row)
            used |= set(row)
assert len(TABLE) == 12 and used == set(A5) and sum(map(len, TABLE)) == 60
CELL = {g: (i, j) for i, row in enumerate(TABLE) for j, g in enumerate(row)}


def left_set(x):
    """The cells of Px, in the order x, px, p^2 x, ..."""
    return [CELL[mul(p, x)] for p in P]


ROW = left_set(TABLE[0][0])
assert ROW == [(0, j) for j in range(5)]
COLS = [left_set(TABLE[r][j]) for r, j in ((2, 0), (2, 3), (7, 1), (7, 4))]
assert COLS == [[(r + k, j) for k in range(5)] for r, j in ((2, 0), (2, 3), (7, 1), (7, 4))]
assert sum(norm(g) for g in A5) == 10

DX, DY = 1.3, 0.62
ALT = ("The same table of 60 points two times, with 12 rows and 5 columns. Left: in each row an arrow goes along the five points. "
       "Right: five sets of five points have marks. One is the whole first row, with large disks. The other four are pieces of "
       "columns: rows 3 to 7 of the columns 1 and 4 with large open circles and squares, and rows 8 to 12 of the columns 2 and "
       "5 with triangles and crosses. An arrow goes along the points of each set.")


def at(cell):
    return cell[1] * DX, -cell[0] * DY


def mark(c, p, kind):
    x, y = p
    r = 0.17
    if kind == "disk":
        c.point(p, r=3.4)
    elif kind == "circle":
        c.point(p, hollow=True, r=3.4)
    elif kind == "square":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", width=0.9)
    elif kind == "triangle":
        c.polygon([(x - r, y - 0.8 * r), (x + r, y - 0.8 * r), (x, y + 1.1 * r)], fill="ink", width=0.9)
    else:
        c.segment((x - r, y - r), (x + r, y + r), width=1.4)
        c.segment((x - r, y + r), (x + r, y - r), width=1.4)


@figure("a15-prim-two-minimal", size=(FULL, 3.2), panels=2, alt=ALT)
def two_minimal(a, b):
    for i in range(12):
        a.arrow((0, -i * DY), (4 * DX + 0.55, -i * DY), color="accent", width=1.0)
        for j in range(5):
            a.point(at((i, j)), r=1.7)
    a.caption = "right translations by $P$"
    seen = {x for s in [ROW, *COLS] for x in s}
    assert len(seen) == 25
    for i in range(12):
        for j in range(5):
            if (i, j) not in seen:
                b.point(at((i, j)), color="muted", r=1.2)
    for s, kind in zip([ROW, *COLS], ("disk", "circle", "square", "triangle", "cross")):
        (x0, y0), (x1, y1) = at(s[0]), at(s[-1])
        end = (x1 + 0.55, y1) if kind == "disk" else (x1, y1 - 0.42)
        b.arrow((x0, y0), end, color="accent", width=1.0)
        for cell in s:
            mark(b, at(cell), kind)
    b.caption = "left translations by $P$"
