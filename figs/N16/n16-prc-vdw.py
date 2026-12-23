"""N16, Chapter 2, fig:prc-vdw. The three colorings of 1, ..., 8 by R and B, up to a change of the two colors, that
have no progression of three terms in one color, and what stops them at 9.

The program lists the colorings from all 2^8 words, and for each one finds a progression that ends at 9 in the color R
and one in the color B. It draws the first by arcs above the row and the second by arcs below.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, tint

ALT = ("Three rows of eight discs with the letters RRBBRRBB, RBRBBRBR and RBBRRBBR, and a ninth place with a question "
       "mark. In each row two arcs above join two places R to the place 9 in equal steps, and two arcs below join two "
       "places B to the place 9 in equal steps.")


def progressions(w, last=False):
    n = len(w)
    return [(a, a + d, a + 2 * d) for d in range(1, n) for a in range(n - 2 * d)
            if w[a] == w[a + d] == w[a + 2 * d] and (not last or a + 2 * d == n - 1)]


GOOD = [w for w in map("".join, product("RB", repeat=8)) if not progressions(w)]
ROWS = ["RRBBRRBB", "RBRBBRBR", "RBBRRBBR"]
assert sorted(GOOD) == sorted(ROWS + [w.translate(str.maketrans("RB", "BR")) for w in ROWS])
STOP = {w: (progressions(w + "R", True)[0], progressions(w + "B", True)[0]) for w in ROWS}
assert STOP["RRBBRRBB"] == ((0, 4, 8), (6, 7, 8))
assert STOP["RBRBBRBR"] == ((2, 5, 8), (4, 6, 8))
assert STOP["RBBRRBBR"] == ((0, 4, 8), (2, 5, 8))


def arc(c, p, q, y, up, color, dash):
    r, m = (q - p) / 2, (p + q) / 2
    h = 0.28 + 0.12 * r
    pts = [(m - r * math.cos(t), y + up * (0.36 + h * math.sin(t))) for t in [math.pi * k / 40 for k in range(41)]]
    c.curve(pts, color=color, width=0.9, dash=dash)


@figure("n16-prc-vdw", size=(FULL * 0.85, 3.5), aspect="equal", alt=ALT)
def vdw(c):
    for k, w in enumerate(ROWS):
        y = -2.35 * k
        for x, q in enumerate(w):
            c.circle((x, y), 0.3, fill=tint("accent", 0.55) if q == "R" else "white", color="ink", width=0.7)
            c.label((x, y), rf"\mathrm{{{q}}}", pos="center", size="footnotesize")
        c.circle((8, y), 0.3, fill="white", color="muted", width=0.7, dash="dashed")
        c.label((8, y), "?", pos="center", size="footnotesize")
        red, blue = STOP[w]
        for p, q in zip(red, red[1:]):
            arc(c, p, q, y, 1, "accent", "solid")
        for p, q in zip(blue, blue[1:]):
            arc(c, p, q, y, -1, "ink", "dashed")
    for x in range(9):
        c.label((x, 1.05), str(x + 1), pos="above", size="scriptsize", color="muted", gap=1)
