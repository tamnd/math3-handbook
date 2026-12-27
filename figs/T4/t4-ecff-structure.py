"""T4, Chapter 6, fig:ecff-structure.

The 9 points of y^2 = x^3 + 2 over F_7 as iP + jQ for 0 <= i, j <= 2, with P = (0, 3) and Q = (3, 1). Column i,
row j holds iP + jQ, so P runs along the bottom row and Q up the left column. The program adds points with the
chord and tangent formulas, checks that 3P = 3Q = O and that the 9 sums are distinct, which shows
E(F_7) = <P> x <Q> is Z/3 x Z/3.
"""

from mhb.figlib import figure

PR, A, B = 7, 0, 2
O = None


def add(p, q):
    if p is O:
        return q
    if q is O:
        return p
    if p[0] == q[0] and (p[1] + q[1]) % PR == 0:
        return O
    if p == q:
        m = (3 * p[0] * p[0] + A) * pow(2 * p[1], -1, PR) % PR
    else:
        m = (q[1] - p[1]) * pow(q[0] - p[0], -1, PR) % PR
    x = (m * m - p[0] - q[0]) % PR
    return (x, (m * (p[0] - x) - p[1]) % PR)


def mult(n, p):
    r = O
    for _ in range(n):
        r = add(r, p)
    return r


PTS = [O] + [(x, y) for x in range(PR) for y in range(PR) if (y * y - x ** 3 - A * x - B) % PR == 0]
assert len(PTS) == 9
P, Q = (0, 3), (3, 1)
assert mult(3, P) is O and mult(3, Q) is O
GRID = {(i, j): add(mult(i, P), mult(j, Q)) for i in range(3) for j in range(3)}
assert len(set(GRID.values())) == 9 and set(GRID.values()) == set(PTS)

ALT = ("A three by three grid of rounded boxes. Bottom row, left to right: O, (0,3), (0,4). Middle row: (3,1), "
       "(6,1), (5,1). Top row: (3,6), (5,6), (6,6). Below the grid, i = 0, 1, 2 under the columns; to the left, j = "
       "0, 1, 2 beside the rows. The corner box O has a border in a second colour.")


def name(p):
    return "O" if p is O else f"({p[0]},{p[1]})"


@figure("t4-ecff-structure", size=(3.2, 2.3), aspect="equal", alt=ALT)
def structure(c):
    c.view(-0.75, 3.35, -0.55, 2.4)
    for (i, j), pt in GRID.items():
        x, y = 1.05 * i, 0.75 * j
        if i == j == 0:
            c.rounded_rect(x, y, x + 0.9, y + 0.6, 0.08, color="accent", width=0.6)
        else:
            c.rounded_rect(x, y, x + 0.9, y + 0.6, 0.08, color="muted", width=0.5)
        c.label((x + 0.45, y + 0.3), name(pt), pos="center", size="small")
    for i in range(3):
        c.label((1.05 * i + 0.45, -0.22), f"i = {i}", pos="center", size="scriptsize")
    for j in range(3):
        c.label((-0.38, 0.75 * j + 0.3), f"j = {j}", pos="center", size="scriptsize")
