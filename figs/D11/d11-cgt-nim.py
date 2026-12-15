"""D11, Chapter 12, fig:cgt-nim. Nim with heaps of 7, 9 and 12 stones.

Left: the three heaps as columns of stones. Right: the heaps in binary, one row each, in the columns 8, 4, 2, 1, and
the nim-sum 7 + 9 + 12 without carry, 0010 = 2, in the last row. The leading 1 of the nim-sum is in the column 2, and
the heap 7 has a 1 there; the winning move turns 7 = 0111 into 0101 = 5, so it takes 2 stones. The method: the
program computes the nim-sum, finds the heap, and checks that the new nim-sum is 0.
"""

from mhb.figlib import FULL, figure, tint

HEAPS = [7, 9, 12]
S = HEAPS[0] ^ HEAPS[1] ^ HEAPS[2]
assert S == 2
LEAD = S.bit_length() - 1
PICK = next(i for i, h in enumerate(HEAPS) if h >> LEAD & 1)
NEW = HEAPS[PICK] ^ S
assert PICK == 0 and NEW == 5 and NEW ^ HEAPS[1] ^ HEAPS[2] == 0

ALT = ("Left: three columns of 7, 9 and 12 discs; the top 2 discs of the first column are hollow. Right: a table "
       "with columns 8, 4, 2, 1 and rows 7 = 0 1 1 1, 9 = 1 0 0 1, 12 = 1 1 0 0, and a last row, the nim-sum, "
       "0 0 1 0. The column 2 is shaded.")


@figure("d11-cgt-nim", size=(FULL, 2.2), panels=2, alt=ALT, share=False)
def nim(left, right):
    for k, h in enumerate(HEAPS):
        x = k * 0.7
        for i in range(h):
            gone = k == PICK and i >= NEW
            left.circle((x, i * 0.2), 0.085, color="ink", width=0.5, fill="white" if gone else tint("ink", 0.4))
        left.label((x, -0.15), str(h), pos="below", size="scriptsize")
    s = 0.42
    rows = [(str(h), h) for h in HEAPS] + [(r"\oplus", S)]
    for b in range(4):
        x = (b + 1) * s
        right.label((x, 0.0), str(8 >> b), pos="center", size="scriptsize", color="muted")
        if 3 - b == LEAD:
            right.polygon([(x - s / 2, -0.2), (x + s / 2, -0.2), (x + s / 2, -0.2 - 4 * s - 0.1),
                           (x - s / 2, -0.2 - 4 * s - 0.1)], color=None, fill=tint("accent", 0.6))
    for r, (name, v) in enumerate(rows):
        y = -(r + 1) * s - (0.1 if r == 3 else 0)
        right.label((0, y), name, pos="center", size="scriptsize")
        for b in range(4):
            right.label(((b + 1) * s, y), str(v >> (3 - b) & 1), pos="center", size="scriptsize")
    right.segment((-0.2, -3.5 * s - 0.03), (4.5 * s, -3.5 * s - 0.03), color="ink", width=0.6)
