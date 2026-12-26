"""C9, Chapter 4, fig:hmsg-tree. A Merkle tree over the eight leaves a, ..., h and the proof for the leaf f.

Leaves hash as SHA-256(0x00 || d) and inner nodes as SHA-256(0x01 || left || right), as in RFC 6962. The program
computes all values, asserts the root a5dac6b1... and the proof (2824a7cc, 49dac0ee, 33376a3b) for the leaf with
index 5, and labels each node with the first four hexadecimal digits of its value.
"""

import hashlib

from mhb.figlib import figure, style, tint


def sha(b):
    return hashlib.sha256(b).digest()


DATA = [c.encode() for c in "abcdefgh"]
LEVELS = [[sha(b"\x00" + d) for d in DATA]]
while len(LEVELS[-1]) > 1:
    p = LEVELS[-1]
    LEVELS.append([sha(b"\x01" + p[2 * i] + p[2 * i + 1]) for i in range(len(p) // 2)])
ROOT = LEVELS[-1][0]
assert ROOT.hex().startswith("a5dac6b1ff1dca13")
I = 5
PATH = [(j, I >> j) for j in range(4)]
PROOF = [(j, (I >> j) ^ 1) for j in range(3)]
assert [LEVELS[j][k].hex()[:8] for j, k in PROOF] == ["2824a7cc", "49dac0ee", "33376a3b"]

ALT = ("A binary tree with eight leaves at the bottom, over the data a to h, then four nodes, two nodes and the root "
       "at the top. Each node shows the first four hexadecimal digits of its value; the root shows a5da. The path "
       "from the leaf f to the root is drawn in colour. The three shaded nodes are the proof for f: the leaf e with "
       "2824, the node over g and h with 49da, and the left one of the two nodes below the root with 3337.")

DX, DY = 0.72, 0.85
BW, BH = 0.56, 0.34


def pos(j, k):
    width = 2 ** j
    return ((k + 0.5) * width * DX, j * DY)


@figure("c9-hmsg-tree", size=(5.3, 2.5), aspect="equal", alt=ALT)
def tree(c):
    for j in range(1, 4):
        for k in range(len(LEVELS[j])):
            x, y = pos(j, k)
            for child in (2 * k, 2 * k + 1):
                cx, cy = pos(j - 1, child)
                hot = (j, k) in PATH and (j - 1, child) in PATH
                c.segment((x, y - BH / 2), (cx, cy + BH / 2), color="accent" if hot else "muted",
                          width=style.VECTOR)
    for j, row in enumerate(LEVELS):
        for k, v in enumerate(row):
            x, y = pos(j, k)
            on_path = (j, k) in PATH
            in_proof = (j, k) in PROOF
            c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.06,
                           color="accent" if on_path else "ink",
                           fill=tint("accent", 0.8) if in_proof else "white")
            c.label((x, y), r"\mathtt{" + v.hex()[:4] + "}", pos="center", size="scriptsize",
                    color="accent" if on_path else "ink")
    for k, d in enumerate(DATA):
        x, y = pos(0, k)
        c.segment((x, y - BH / 2 - 0.22), (x, y - BH / 2), color="accent" if k == I else "muted",
                  width=style.VECTOR)
        c.label((x, y - BH / 2 - 0.22), r"\mathtt{" + d.decode() + "}", pos="below", size="footnotesize",
                color="accent" if k == I else "ink")
