"""D11, Chapter 8, fig:tile-solitaire. The solitaire of IMO 1993, Problem 3.

Left: a 6 by 6 block of pieces with the colour (x + y) mod 3 written in each square, 12 squares of each colour, and
one jump. A jump touches three squares in a line, one of each colour: two counts fall by 1 and one rises by 1, so the
three counts change parity together. Right: the move that removes three pieces in a column with the help of a fourth
piece beside the top one, in three jumps, from left to right; the fourth piece ends where it started.

The method: the program checks the colour counts and the jump of the left panel, and plays the three jumps of the
right panel. It then plays the whole construction of the proof for every n up to 20 that 3 does not divide: it
removes the top three rows of the block, then the three right columns, by the move of the right panel and a move for
the last two columns, until a block of side 1, 2 or 4 is left, and it finishes these by fixed lists of jumps. It checks
that every jump is legal and that one piece remains. For n divisible by 3 it checks that the parities of the three
counts are equal at the start.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint


def jump(board, a, b):
    """Jump the piece at a over the middle square to the empty square b, and remove the piece it jumps over."""
    mid = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 2 and (a[0] == b[0] or a[1] == b[1])
    assert a in board and mid in board and b not in board, (a, b)
    board -= {a, mid}
    board.add(b)


def clear_top(board, xl, xr, top, T):
    """Remove the top three rows of the block of columns xl to xr whose top row is top. T maps the local square
    (u, v) of this description to the board, so that the same moves clear columns when T exchanges the axes."""
    def j(a, b):
        jump(board, T(a), T(b))
    for x in range(xr, xl + 1, -1):  # the three pieces of column x, with the helper at (x - 1, top)
        j((x - 1, top), (x + 1, top))
        j((x, top - 2), (x, top))
        j((x + 1, top), (x - 1, top))
    x = xl  # the last two columns, with the helper at (xl, top - 3)
    for (a, b, c, d) in ((0, 0, 2, 0), (0, -1, 2, -1), (0, -3, 0, -1), (2, 0, 2, -2), (2, -2, 0, -2),
                         (0, -1, 0, -3)):
        j((x + a, top + b), (x + c, top + d))


BASE = {
    1: [],
    2: [((0, 0), (2, 0)), ((0, 1), (2, 1)), ((2, 1), (2, -1))],
    4: [((0, 1), (0, -1)), ((0, 2), (0, 4)), ((1, 1), (1, -1)), ((0, -1), (2, -1)), ((1, 2), (1, 4)),
        ((0, 4), (2, 4)), ((2, 0), (4, 0)), ((3, 2), (3, 0)), ((3, 3), (1, 3)), ((2, 1), (2, 3)), ((2, 4), (2, 2)),
        ((4, 0), (2, 0)), ((2, -1), (2, 1)), ((2, 1), (2, 3)), ((1, 3), (3, 3))],
}


def play(n):
    board = {(x, y) for x in range(n) for y in range(n)}
    m = n
    while m not in BASE:  # the block is columns 0..m-1, rows 0..m-1
        clear_top(board, 0, m - 1, m - 1, lambda p: p)
        clear_top(board, 0, m - 4, m - 1, lambda p: (p[1], p[0]))
        m -= 3
        assert board == {(x, y) for x in range(m) for y in range(m)}
    for a, b in BASE[m]:
        jump(board, a, b)
    return board


for n in range(1, 21):
    if n % 3:
        assert len(play(n)) == 1
    else:
        cnt = Counter((x + y) % 3 for x in range(n) for y in range(n))
        assert len({cnt[k] % 2 for k in range(3)}) == 1


def colour(p):
    return (p[0] + p[1]) % 3


N = 6
BLOCK = {(x, y) for x in range(N) for y in range(N)}
assert Counter(colour(p) for p in BLOCK) == Counter({0: 12, 1: 12, 2: 12})
J = ((4, 5), (6, 5))
after = set(BLOCK)
jump(after, *J)
CA = Counter(colour(p) for p in after)
assert [CA[k] for k in range(3)] == [11, 11, 13]

FRAMES = [{(1, 2), (1, 1), (1, 0), (0, 2)}]
MOVES = [((0, 2), (2, 2)), ((1, 0), (1, 2)), ((2, 2), (0, 2))]
for a, b in MOVES:
    nb = set(FRAMES[-1])
    jump(nb, a, b)
    FRAMES.append(nb)
assert FRAMES[-1] == {(0, 2)}

FILL = [tint("series1", 0.6), tint("series2", 0.6), tint("series3", 0.6)]
S = 0.26
ALT = ("Left: a six by six block of squares with a piece on each and the colour 0, 1 or 2 written in it; the "
       "colours repeat along each diagonal. An arrow shows a piece at the right end of the top row jumping over its "
       "neighbour to the empty square beyond the block. Under it: the counts 12, 12, 12 of the colours 0, 1, 2 "
       "become 11, 11, 13. Right: four small boards of three by three squares. The first has three pieces in the "
       "middle column and a fourth piece to the left of the top one; three jumps, one between each pair of boards, "
       "leave only the fourth piece in its place.")


def sq(c, x0, y0, p, s, fill=None):
    x, y = x0 + p[0] * s, y0 + p[1] * s
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", width=0.4, fill=fill)


@figure("d11-tile-solitaire", size=(FULL, 2.2), panels=2, alt=ALT)
def solitaire(left, right):
    for p in sorted(BLOCK | {J[1]}):
        sq(left, 0, 0, p, S, fill=FILL[colour(p)] if p in BLOCK else None)
        left.label(((p[0] + 0.5) * S, (p[1] + 0.5) * S), str(colour(p)), pos="center", size="scriptsize")
    a, b = J
    left.arrow(((a[0] + 0.5) * S, (a[1] + 0.85) * S), ((b[0] + 0.5) * S, (b[1] + 0.85) * S), width=1.0)
    left.label((N * S / 2, -0.05), r"12,\ 12,\ 12 \ \to\ 11,\ 11,\ 13", pos="below", size="footnotesize")
    s, gap = 0.27, 0.3
    for k, fr in enumerate(FRAMES):
        x0 = k * (3 * s + gap)
        for u in range(3):
            for v in range(3):
                sq(right, x0, 0, (u, v), s)
        for p in fr:
            right.circle((x0 + (p[0] + 0.5) * s, (p[1] + 0.5) * s), 0.09, color="ink", width=0.6,
                         fill=tint("ink", 0.55))
        if k < len(MOVES):
            a, b = MOVES[k]
            right.arrow((x0 + (a[0] + 0.5) * s, (a[1] + 0.5) * s), (x0 + (b[0] + 0.5) * s, (b[1] + 0.5) * s),
                        color="ink", width=1.0)
