"""D14, Chapter 3, fig:spcx-tqbf. Two formulas for a path of length 2^i: two copies at each level, or one.

The program checks on all graphs with three vertices that the two recursions say the same, and counts the copies.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

LEVELS = 3
V = range(3)
PAIRS = [(u, v) for u in V for v in V if u != v]


def two(g, c, d, i):
    return c == d or (c, d) in g if i == 0 else any(two(g, c, e, i - 1) and two(g, e, d, i - 1) for e in V)


def one(g, c, d, i):
    if i == 0:
        return c == d or (c, d) in g
    return any(all(one(g, u, w, i - 1) for u in V for w in V if (u, w) in ((c, e), (e, d))) for e in V)


for bits in product((0, 1), repeat=len(PAIRS)):
    g = {p for p, b in zip(PAIRS, bits) if b}
    assert all(two(g, c, d, i) == one(g, c, d, i) for c in V for d in V for i in range(3))
COPIES = [2**(LEVELS - i) for i in range(LEVELS, -1, -1)]
assert COPIES == [1, 2, 4, 8]

ALT = ("Left, a tree of boxes with 1, 2, 4 and 8 boxes in its four rows. The box at the top is for C and D, and the two "
       "boxes below it are for C, E and for E, D. Right, one box in each of four rows. The box at the top is for C and D, "
       "and the next one is for U and W. Between two rows stand two arrows. At the first two arrows stand the choices C, E and E, "
       "D for the pair U, W.")


@figure("d14-spcx-tqbf", size=(FULL, 2.0), alt=ALT)
def tqbf(c):
    dy = 1.3
    size = {3: r"2^i", 2: r"2^{i-1}", 1: r"2^{i-2}", 0: r"2^{i-3}"}

    def box(x, y, words, w, on):
        c.rounded_rect(x - w, y - 0.28, x + w, y + 0.28, 0.1, width=0.6, fill=tint("accent", 0.7) if on else "white")
        if words:
            c.label((x, y), words, pos="center", size="footnotesize")
    dx = 0.95
    for i in range(LEVELS, -1, -1):
        for k in range(COPIES[LEVELS - i]):
            x = dx * (k * 2**i + (2**i - 1) / 2)
            if i:
                for e in (0, 1):
                    c.segment((x, dy * i), (dx * ((2 * k + e) * 2**(i - 1) + (2**(i - 1) - 1) / 2), dy * (i - 1)), width=0.6)
            box(x, dy * i, {(3, 0): "C, D", (2, 0): "C, E", (2, 1): "E, D"}.get((i, k), ""), 0.52 if i > 1 else 0.36, True)
        c.label((8.7, dy * i), size[i], pos="center", size="footnotesize")
        x = 11.6
        if i:
            for side in (-1, 1):
                c.path([(x + side * 0.3, dy * i - 0.32), (x + side * 0.55, dy * (i - 0.5)), (x + side * 0.3, dy * (i - 1) + 0.33)],
                       width=0.8, arrow="->", smooth=True)
        box(x, dy * i, {3: "C, D", 2: "U, W"}.get(i, ""), 0.52, True)
    c.label((11.6 - 0.75, 2.5 * dy), "C, E", pos="left", size="footnotesize")
    c.label((11.6 + 0.75, 2.5 * dy), "E, D", pos="right", size="footnotesize")
    c.text((dx * 3.5, -0.45), "8 copies", pos="below", size="footnotesize")
    c.text((11.6, -0.45), "1 copy", pos="below", size="footnotesize")
