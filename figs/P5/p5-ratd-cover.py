"""P5, Chapter 11, fig:ratd-cover. Balls of radius 1 in the words of three bits.

The words are the corners of a cube. The program checks that the ball around 000 has 4 words, and that the balls around
000 and 111 hold each word exactly once.
"""

from itertools import product

from mhb.figlib import FULL, figure

WORDS = ["".join(w) for w in product("01", repeat=3)]


def far(u, v):
    return sum(a != b for a, b in zip(u, v))


BALL = {c: [w for w in WORDS if far(c, w) <= 1] for c in ("000", "111")}
assert BALL["000"] == ["000", "001", "010", "100"]
assert sorted(BALL["000"] + BALL["111"]) == WORDS
EDGES = [(u, v) for u in WORDS for v in WORDS if u < v and far(u, v) == 1]
assert len(EDGES) == 12

ALT = ("Two copies of a cube whose corners are the words of three bits. (a) The corner 000 is a large full circle. Thick "
       "edges join it to the corners 001, 010 and 100, which are full. The other four corners are open circles. (b) The "
       "same ball, and a second one: a large square at 111 with thick edges to the squares at 011, 101 and 110. Each "
       "corner belongs to exactly one of the two balls.")


def place(w):
    x, y, z = map(int, w)
    return 2.0 * x + 0.8 * z, 2.0 * y + 0.62 * z


SIDE = {"000": "below left", "100": "below right", "010": "above left", "110": "below right",
        "001": "above left", "101": "right", "011": "above left", "111": "above right"}


@figure("p5-ratd-cover", size=(FULL, 2.3), panels=2, alt=ALT)
def cover(a, b):
    for c, centers in ((a, ["000"]), (b, ["000", "111"])):
        for u, v in EDGES:
            c.segment(place(u), place(v), color="muted", width=0.6)
        for m in centers:
            for w in BALL[m]:
                if w != m:
                    c.segment(place(m), place(w), color="accent" if m == "000" else "ink", width=1.8)
        for w in WORDS:
            (x, y), m = place(w), next((m for m in centers if w in BALL[m]), None)
            s = 0.15 if w == m else 0.09
            if m == "111":
                c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="ink", color="ink",
                          width=0.8)
            else:
                c.circle((x, y), s, fill="accent" if m else "white", color="accent" if m else "ink", width=0.8)
            c.label((x, y), w, pos=SIDE[w], size="footnotesize", gap=10 if w == m == "111" else 6)
    a.caption, b.caption = "one ball", "two balls"
