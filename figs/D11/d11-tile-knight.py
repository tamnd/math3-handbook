"""D11, Chapter 8, fig:tile-knight. Two colourings of the 4 by 6 board for the knight.

Left: the chessboard colouring; a knight move always changes the colour, shown by the moves from the square (2, 1).
Right: the outer rows 0 and 3 against the inner rows 1 and 2; a knight on an outer row always moves to an inner row,
shown by the moves from the square (1, 0). The method: the program checks both facts for every knight move on the
4 by n board for n up to 12, and checks by a search that the 4 by n board has no closed knight's tour for n up to 6.
"""

from mhb.figlib import FULL, figure, tint

STEPS = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]


def moves(p, n, m=4):
    return [(p[0] + a, p[1] + b) for a, b in STEPS if 0 <= p[0] + a < n and 0 <= p[1] + b < m]


def outer(p):
    return p[1] in (0, 3)


for n in range(1, 13):
    for x in range(n):
        for y in range(4):
            for q in moves((x, y), n):
                assert (x + y) % 2 != (q[0] + q[1]) % 2
                if outer((x, y)):
                    assert not outer(q)


def closed_tour(n):
    cells = [(x, y) for x in range(n) for y in range(4)]
    start = cells[0]
    seen = {start}

    def go(p):
        if len(seen) == len(cells):
            return start in moves(p, n)
        for q in moves(p, n):
            if q not in seen:
                seen.add(q)
                if go(q):
                    return True
                seen.discard(q)
        return False

    return go(start)


assert not any(closed_tour(n) for n in range(1, 7))

N, S = 6, 0.3
A, B = (2, 1), (1, 0)
assert len(moves(A, N)) == 6 and len(moves(B, N)) == 3
ALT = ("Two boards of four rows and six columns. Left: a chessboard pattern, a knight square marked, and arrows to "
       "its six knight moves, all on squares of the other colour. Right: the top and bottom rows shaded and the two "
       "middle rows white; a knight square on the bottom row is marked, and its three knight moves all end in the "
       "middle rows.")


def board(c, fill):
    for x in range(N):
        for y in range(4):
            c.polygon([(x * S, y * S), ((x + 1) * S, y * S), ((x + 1) * S, (y + 1) * S), (x * S, (y + 1) * S)],
                      color="muted", width=0.4, fill=fill((x, y)))


def star(c, p, n):
    c0 = ((p[0] + 0.5) * S, (p[1] + 0.5) * S)
    c.circle(c0, 0.08, color="ink", width=0.6, fill=tint("ink", 0.3))
    for q in moves(p, n):
        c.arrow(c0, ((q[0] + 0.5) * S, (q[1] + 0.5) * S), width=0.8)


@figure("d11-tile-knight", size=(FULL, 1.6), panels=2, alt=ALT)
def knight(left, right):
    board(left, lambda p: tint("accent", 0.55) if (p[0] + p[1]) % 2 == 0 else "white")
    star(left, A, N)
    board(right, lambda p: tint("accent", 0.55) if outer(p) else "white")
    star(right, B, N)
