"""P7, Chapter 8, fig:mnlb-packing. The functions G_w of the proof for four words of 8 bits, with the exponent 1. The program checks
that any two of the words differ in four places, and that the squared distances are the same.
"""

import math

from mhb.figlib import FULL, figure

WORDS = ("11110000", "11001100", "10101010", "10010110")
assert all(sum(a != b for a, b in zip(v, w)) == 4 for v in WORDS for w in WORDS if v != w)


def eta(u):
    return math.exp(1 - 1 / (1 - u * u)) if abs(u) < 1 else 0.0


def wave(word, x):
    k = min(int(8 * x), 7)
    u = 8 * x - k
    return eta(4 * u - 1) - eta(4 * u - 3) if word[k] == "1" else 0.0


XS = [i / 320 for i in range(321)]
SQUARES = [sum((wave(v, x) - wave(w, x)) ** 2 for x in XS[:-1]) / 320 for i, v in enumerate(WORDS) for w in WORDS[:i]]
assert max(SQUARES) - min(SQUARES) < 1e-12 and SQUARES[0] > 0.1

ALT = ("Four pictures of the interval from 0 to 1, cut into eight cells. In a cell with the bit 1 the curve goes up and then "
       "equally far down. In a cell with the bit 0 it is flat. (a) The waves are in the cells 1 to 4. (b) They are in the cells 1, 2, 5, 6. "
       "(c) They are in the cells 1, 3, 5, 7. (d) They are in the cells 1, 4, 6, 7.")


@figure("p7-mnlb-packing", size=(FULL, 1.25), panels=4, share=False, aspect="auto", alt=ALT)
def packing(*panels):
    for c, word in zip(panels, WORDS):
        c.view(-0.02, 1.02, -1.75, 1.25)
        c.segment((0, 0), (1, 0), color="muted", width=0.4)
        for k in range(9):
            c.segment((k / 8, -0.14), (k / 8, 0.14), color="muted", width=0.4)
        c.curve([(x, wave(word, x)) for x in XS], width=1.0)
        for k, bit in enumerate(word):
            c.label(((k + 0.5) / 8, -1.45), bit, pos="center", size="scriptsize")
