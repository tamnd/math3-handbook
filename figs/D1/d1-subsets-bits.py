"""D1, Chapter 1, fig:subsets-bits. The eight subsets of {1, 2, 3} with their binary words.

Row m (m = 0, ..., 7) shows the number m, the three cells of the word, and the subset. Cell i is filled, and position
i of the word is 1, exactly when i is in the subset; bit i - 1 of m is that position, so the word read from right to
left is m in binary. The method: the program builds the rows from the masks 0 to 7 with the rule of
alg:enumerate-subsets, and checks that the eight subsets are different and that the word of each row read from right
to left is its mask in binary.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell  # noqa: E402

from mhb.figlib import figure  # noqa: E402

N = 3
ROWS = []
for mask in range(1 << N):
    s = [i + 1 for i in range(N) if mask >> i & 1]
    word = "".join("1" if i in s else "0" for i in range(1, N + 1))
    assert int(word[::-1], 2) == mask
    ROWS.append((mask, word, s))
assert len({tuple(s) for _, _, s in ROWS}) == 1 << N

ALT = ("A table of eight rows. Each row has a number from 0 to 7, three cells under the headings 1, 2, 3, and a "
       "subset. Filled cells mark the elements of the subset: 0, 000, the empty set; 1, 100, {1}; 2, 010, {2}; 3, "
       "110, {1, 2}; 4, 001, {3}; 5, 101, {1, 3}; 6, 011, {2, 3}; 7, 111, {1, 2, 3}.")

S = 0.3


def set_tex(s):
    return r"\varnothing" if not s else r"\{" + ", ".join(map(str, s)) + r"\}"


@figure("d1-subsets-bits", size=(2.6, 3.0), alt=ALT)
def bits(c):
    xc = 0.6
    c.text((0.0, 0.17), "mask", pos="center")
    for i in range(N):
        c.label((xc + i * S + S / 2, 0.17), str(i + 1), pos="center")
    c.text((xc + N * S + 0.25, 0.17), "subset", pos="right")
    for mask, word, s in ROWS:
        y = -mask * S - S
        c.label((0.0, y + S / 2), str(mask), pos="center")
        for i in range(N):
            cell(c, xc + i * S, y, S, word[i] == "1", text=word[i], size="footnotesize")
        c.label((xc + N * S + 0.25, y + S / 2), set_tex(s), pos="right")
