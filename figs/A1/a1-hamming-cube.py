"""A1, Chapter 4, fig:hamming-cube. The seven places of the Hamming code and the code words of weight 3.

Place j is a dot marked j. Column j of the check matrix H is j written in binary, with the lowest bit on top.
Each of the seven lines (the three sides, the three medians and the circle) holds three places whose binary
numbers add to 0 over F_2, so a word with 1 in these three places and 0 elsewhere is a code word. The other
code words are 0, the seven complements of the lines (weight 4) and the word of all ones. The method: the program
lists the lines, checks that each one has binary sum 0, and counts 1 + 7 + 7 + 1 = 16 code words by a search
over all 128 words.
"""

import itertools
import math

from mhb.figlib import WIDE, figure, style

R = 1.0
TOP, LEFT, RIGHT = (0.0, R), (-R * math.sqrt(3) / 2, -R / 2), (R * math.sqrt(3) / 2, -R / 2)


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


PT = {1: TOP, 2: LEFT, 4: RIGHT, 3: mid(TOP, LEFT), 5: mid(TOP, RIGHT), 6: mid(LEFT, RIGHT), 7: (0.0, 0.0)}
LINES = [(1, 2, 3), (1, 4, 5), (2, 4, 6), (1, 6, 7), (2, 5, 7), (3, 4, 7), (3, 5, 6)]
assert all(a ^ b ^ c == 0 for a, b, c in LINES)


def syndrome(word):
    s = 0
    for j, bit in enumerate(word, start=1):
        if bit:
            s ^= j
    return s


CODE = [w for w in itertools.product((0, 1), repeat=7) if syndrome(w) == 0]
assert len(CODE) == 16
WEIGHTS = sorted(sum(w) for w in CODE)
assert WEIGHTS == [0] + [3] * 7 + [4] * 7 + [7]
assert {tuple(j + 1 for j in range(7) if w[j]) for w in CODE if sum(w) == 3} == set(LINES)

POS = {1: "above", 2: "below left", 4: "below right", 3: "above left", 5: "above right", 6: "below", 7: 60}
SHOW = (1, 2, 3)                  # the line drawn in the accent: the code word 1110000

ALT = ("A triangle with its three corners, the midpoints of its sides and its centre: seven dots marked 1 to 7. "
       "Seven lines join them: the three sides, the three medians and the circle through the midpoints. "
       "The side through 1, 3 and 2 is coloured.")


@figure("a1-hamming-cube", size=(WIDE, 2.3), alt=ALT)
def fano(c):
    c.view(-1.2, 1.2, -0.75, 1.2)
    for line in LINES:
        if line == (3, 5, 6):
            continue
        pts = sorted((PT[j] for j in line), key=lambda p: (p[0], p[1]))
        col, w = ("accent", style.CURVE) if line == SHOW else ("ink", style.VECTOR)
        c.segment(pts[0], pts[-1], color=col, width=w)
    c.circle((0.0, 0.0), R / 2, color="ink", width=style.VECTOR)
    for j, p in PT.items():
        c.point(p, str(j), pos=POS[j], color="accent" if j in SHOW else "ink", r=2.2)
