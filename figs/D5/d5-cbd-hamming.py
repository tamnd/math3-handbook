"""D5, Chapter 4, fig:cbd-hamming. Disjoint balls of radius 1 in the 64 binary words of length 6.

The word x1...x6 is the cell in row x1x2x3 and column x4x5x6. The code is the linear code of 8 words with the check
x4 = x2 + x3, x5 = x1 + x3, x6 = x1 + x2, of minimum distance 3. The program checks the distance, that the 8 balls of
radius 1 have 7 words each and are disjoint, and that 8 words stay outside. A ball is a codeword with 3 cells in its
row and 3 cells in its column. Each cell of a ball carries the number of its codeword.
"""

from itertools import product

from mhb.figlib import figure, tint

CODE = [(a << 5) | (b << 4) | (d << 3) | ((b ^ d) << 2) | ((a ^ d) << 1) | (a ^ b) for a, b, d in product((0, 1), repeat=3)]
assert min((x ^ y).bit_count() for i, x in enumerate(CODE) for y in CODE[:i]) == 3
OWNER = {}
for i, x in enumerate(CODE):
    for y in [x] + [x ^ (1 << b) for b in range(6)]:
        assert y not in OWNER
        OWNER[y] = i
assert len(OWNER) == 56 and 64 // 7 == 9
SHADES = [tint("series1", 0.62), tint("series2", 0.62), tint("series3", 0.62), tint("series4", 0.62),
          tint("series1", 0.85), tint("series2", 0.85), tint("series3", 0.85), tint("series4", 0.85)]

ALT = ("A square grid of 8 by 8 cells, one for each binary word of length 6. Rows are named by the first three bits "
       "and columns by the last three. Eight codewords, one in each row and two in each of the columns 000, 011, 101 "
       "and 110, have a thick frame. Each has six more cells of its shade and number, three in its row and three in "
       "its column. No cell belongs to two balls, and 8 white cells belong to none.")


@figure("d5-cbd-hamming", size=(3.6, 3.0), alt=ALT)
def hamming(c):
    for y in range(64):
        r, k = y >> 3, y & 7
        i = OWNER.get(y)
        box = [(k, -r), (k + 1, -r), (k + 1, 1 - r), (k, 1 - r)]
        c.polygon(box, color="light", width=0.4, fill="white" if i is None else SHADES[i])
        if i is not None:
            c.label((k + 0.5, 0.5 - r), str(i + 1), pos="center", size="footnotesize", gap=0)
    for x in CODE:
        r, k = x >> 3, x & 7
        c.polygon([(k, -r), (k + 1, -r), (k + 1, 1 - r), (k, 1 - r)], color="ink", width=1.4)
    for i in range(8):
        c.label((-0.1, 0.5 - i), f"{i:03b}", pos="left", size="scriptsize", color="muted")
        c.label((i + 0.5, 1.05), f"{i:03b}", pos="above", size="scriptsize", color="muted")
