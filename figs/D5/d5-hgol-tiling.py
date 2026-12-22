"""D5, Chapter 3, fig:hgol-tiling. The 128 words of F_2^7 as 16 balls of radius 1.

The program lists the 16 codewords of the [7,4] code of A1, and for each of them the 7 words at distance 1. It checks
that the 16 sets of 8 words are disjoint and cover all 128 words. Each ball is drawn as a star: the codeword in the
center and the 7 other words around it.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

CODE = [w for w in range(128) if not any(sum(w >> (j - 1) & 1 for j in range(1, 8) if j & k) % 2 for k in (1, 2, 4))]
NAMES = sorted("".join(str(w >> i & 1) for i in range(7)) for w in CODE)
BALLS = [{w} | {w ^ 1 << i for i in range(7)} for w in CODE]
assert len(CODE) == 16 and all(len(b) == 8 for b in BALLS)
assert sum(map(len, BALLS)) == len(set().union(*BALLS)) == 128

ALT = ("Sixteen separate stars in two rows of eight. Each star has a center point and seven hollow points around it, "
       "joined to the center by segments. Below each star is its codeword, from 0000000 to 1111111.")


@figure("d5-hgol-tiling", size=(FULL, 2.1), alt=ALT)
def tiling(c):
    for i, name in enumerate(NAMES):
        x, y = 2.6 * (i % 8), -3.4 * (i // 8)
        for s in range(7):
            a = pi / 2 + 2 * pi * s / 7
            p = (x + cos(a), y + sin(a))
            c.segment((x, y), p, color="muted", width=0.6)
            c.point(p, color="ink", hollow=True, r=1.6)
        c.point((x, y), color="accent", r=2.4)
        c.label((x, y - 1.15), name, pos="below", size="scriptsize")
