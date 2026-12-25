"""D5, Chapter 6, fig:cycc-burst. A cyclic burst of length 5 on a circle of 15 positions.

The nonzero letters are at 13, 14 and 2. The program finds the least arc of consecutive positions that contains them, and
checks that 1 + x + x^4 divides no word that is a burst of length at most 4.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

N, WORD = 15, {13, 14, 2}


def arc(w):
    for b in range(1, N + 1):
        for i in range(N):
            a = [(i + j) % N for j in range(b)]
            if w <= set(a):
                return a


ARC = arc(WORD)
assert ARC == [13, 14, 0, 1, 2]


def rem(a, g=0b10011):
    while a.bit_length() >= g.bit_length():
        a ^= g << (a.bit_length() - g.bit_length())
    return a


for start in range(N):
    for f in range(1, 16):
        assert rem(sum(1 << ((start + j) % N) for j in range(4) if f >> j & 1))

ALT = ("A circle with 15 positions, 0 to 14, clockwise from the top. The points 13, 14 and 2 are filled, the others are "
       "hollow. An arc outside the circle runs over the five positions 13, 14, 0, 1, 2.")


@figure("d5-cycc-burst", size=(FULL * 0.6, 2.7), alt=ALT)
def draw(c):
    def at(i, r=1.0):
        t = pi / 2 - 2 * pi * i / N
        return r * cos(t), r * sin(t)

    c.circle((0, 0), 1, color="light", width=0.7)
    steps = [-2.35 + 4.7 * j / 60 for j in range(61)]
    c.path([at(s, 1.34) for s in steps], color="accent", width=1.6)
    for i in range(N):
        on = i in WORD
        c.point(at(i), color="accent" if on else "ink", r=3.0, hollow=not on)
        c.label(at(i, 1.17), str(i), pos="center", size="scriptsize", gap=0)
    c.text((0, 0), "length 5", pos="center", size="footnotesize")
