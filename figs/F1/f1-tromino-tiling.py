"""F1, Chapter 7, fig:tromino-tiling. A board of 2^n by 2^n squares with one square removed is tiled by L-trominoes.

(a) n = 1: the board is one tromino. (b) n = 2: the board is cut into four quarters of 2 by 2; one tromino at the
centre (marked) covers one square of each quarter that does not hold the hole, and each quarter then has one square
missing, as in (a). (c) n = 3: the same step, applied again inside each quarter. The method: the program tiles the
board by the recursion of the proof, then checks that each piece is an L of three squares, that the pieces and the
hole cover each square exactly once, and that there are (4^n - 1) / 3 pieces.
"""

from mhb.figlib import FULL, figure


def tile(n, hole):
    """The tiling of the 2^n board without `hole`: a dict from each square to the number of its piece."""
    piece = {}
    count = [0]

    def rec(x0, y0, size, h):
        if size == 1:
            return
        half = size // 2
        quads = [(x0, y0), (x0 + half, y0), (x0, y0 + half), (x0 + half, y0 + half)]
        centre = [(x0 + half - 1, y0 + half - 1), (x0 + half, y0 + half - 1),
                  (x0 + half - 1, y0 + half), (x0 + half, y0 + half)]
        holes = []
        pid = count[0]
        used = False
        for (qx, qy), cc in zip(quads, centre):
            if qx <= h[0] < qx + half and qy <= h[1] < qy + half:
                holes.append(h)
            else:
                piece[cc] = pid
                used = True
                holes.append(cc)
        assert used
        count[0] += 1
        for (qx, qy), hh in zip(quads, holes):
            rec(qx, qy, half, hh)

    rec(0, 0, 2 ** n, hole)
    return piece, count[0]


CASES = [(1, (1, 1)), (2, (0, 3)), (3, (5, 1))]
TILINGS = []
for n, hole in CASES:
    piece, cnt = tile(n, hole)
    side = 2 ** n
    assert cnt == (4 ** n - 1) // 3
    assert set(piece) | {hole} == {(i, j) for i in range(side) for j in range(side)} and hole not in piece
    for p in range(cnt):
        cells = [q for q, v in piece.items() if v == p]
        xs, ys = {q[0] for q in cells}, {q[1] for q in cells}
        assert len(cells) == 3 and len(xs) == 2 and len(ys) == 2      # an L: three squares of a 2 by 2 block
    TILINGS.append((n, hole, piece))

ALT = ("Three square boards. (a) A 2 by 2 board with its top right square black and the other three squares one "
       "L-shaped piece. (b) A 4 by 4 board with one black square, cut into five L-shaped pieces; the piece at the "
       "centre is shaded. (c) An 8 by 8 board with one black square, cut into 21 L-shaped pieces; the piece at the "
       "centre is shaded.")


def draw(c, n, hole, piece, s):
    side = 2 ** n
    centre_piece = 0
    for (i, j), p in piece.items():
        if p == centre_piece:
            c.polygon([(i * s, j * s), ((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s), (i * s, (j + 1) * s)],
                      fill="accent!40", color=None)
    hx, hy = hole
    c.polygon([(hx * s, hy * s), ((hx + 1) * s, hy * s), ((hx + 1) * s, (hy + 1) * s), (hx * s, (hy + 1) * s)],
              fill="ink", color=None)
    for i in range(side):
        for j in range(side):
            for (di, dj), seg in (((1, 0), (((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s))),
                                  ((0, 1), ((i * s, (j + 1) * s), ((i + 1) * s, (j + 1) * s)))):
                a, b = piece.get((i, j), -1), piece.get((i + di, j + dj), -1)
                inside = i + di < side and j + dj < side
                if not inside:
                    continue
                if a == b and a != -1:
                    c.segment(*seg, color="muted", width=0.3)
                else:
                    c.segment(*seg, color="ink", width=0.9)
    c.polygon([(0, 0), (side * s, 0), (side * s, side * s), (0, side * s)], color="ink", width=0.9)


@figure("f1-tromino-tiling", size=(FULL, 1.95), panels=3, share=False, alt=ALT)
def trominoes(a, b, c):
    for cv, (n, hole, piece), cap in zip((a, b, c), TILINGS, ("$n = 1$", "$n = 2$", "$n = 3$")):
        draw(cv, n, hole, piece, 1.0)
        cv.caption = cap
