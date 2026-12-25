"""C9, Chapter 3, fig:symc-sbox. The table of differences of the AES S-box beside that of a random permutation.

The program computes both tables for all 256 differences. It asserts that the largest entry of the S-box outside the
zero row is 4 and that each such row has one entry 4 and 126 entries 2. It draws the corner with the input and output
differences 01 to 20.
"""

import random

from mhb.figlib import figure, tint


def mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a = a << 1 ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return p


def sbox(x):
    inv = next((y for y in range(256) if mul(x, y) == 1), 0)
    r = inv
    for j in range(1, 5):
        r ^= (inv << j | inv >> 8 - j) & 0xFF
    return r ^ 0x63


def table(s):
    d = [[0] * 256 for _ in range(256)]
    for a in range(256):
        for x in range(256):
            d[a][s[x] ^ s[x ^ a]] += 1
    return d


S = [sbox(x) for x in range(256)]
R = list(range(256))
random.Random(1).shuffle(R)
DS, DR = table(S), table(R)
assert max(max(row) for row in DS[1:]) == 4
assert all(row.count(4) == 1 and row.count(2) == 126 for row in DS[1:])
TOP = max(max(row) for row in DR[1:])
assert TOP == 12
N = 32
CORNER = max(DR[a][b] for a in range(1, N + 1) for b in range(1, N + 1))
assert CORNER == 8
FILL = {2: tint("accent", 0.8), 4: tint("accent", 0.35), 6: "ink", 8: "ink"}

ALT = ("Two grids of 32 by 32 small cells. In the first, for the S-box, about half of the cells are light, a few are "
       "darker, and none is black. In the second, for a random permutation, some cells are black, where a "
       "difference occurs six times or more.")


@figure("c9-symc-sbox", size=(4.6, 2.35), panels=2, alt=ALT)
def tables(a, b):
    for c, d, words in ((a, DS, "S-box of AES"), (b, DR, "random permutation")):
        c.view(-0.3, N + 0.3, -0.3, N + 0.3)
        for i in range(N):
            for j in range(N):
                v = d[i + 1][j + 1]
                if v:
                    x, y = j, N - 1 - i
                    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=FILL[v], color=None)
        c.polygon([(0, 0), (N, 0), (N, N), (0, N)], color="muted", width=0.5)
        c.caption = words
