"""P7, Chapter 8, fig:mnlb-cube. The cube with the 8 words of 3 bits. The program finds the edges as the pairs of words that differ
in one bit, and draws the edges for the first bit thick.
"""

from itertools import product

from mhb.figlib import WIDE, figure

WORDS = list(product((0, 1), repeat=3))
EDGES = [(v, w) for v in WORDS for w in WORDS if v < w and sum(a != b for a, b in zip(v, w)) == 1]
FIRST = [(v, w) for v, w in EDGES if v[0] != w[0]]
assert len(EDGES) == 12 and len(FIRST) == 4


def place(w):
    """The first bit goes to the right, the third one up, and the second one to the back."""
    return (2.2 * w[0] + 0.9 * w[1], 1.6 * w[2] + 0.62 * w[1])


ALT = ("A cube in perspective. Its corners have the words 000, 001, 010, 011, 100, 101, 110 and 111. The four parallel edges that go "
       "from a word with the first bit 0 to a word with the first bit 1 are thick. The other eight edges are thin.")


@figure("p7-mnlb-cube", size=(0.55 * 5.3, 1.75), alt=ALT)
def cube(c):
    for v, w in EDGES:
        if (v, w) not in FIRST:
            c.segment(place(v), place(w), color="ink", width=0.5)
    for v, w in FIRST:
        c.segment(place(v), place(w), color="accent", width=2.0)
    for w in WORDS:
        c.point(place(w), "".join(map(str, w)), pos=("below" if w[2] == 0 else "above") + (" left" if w[0] == 0 else " right"), r=1.8,
                size="footnotesize", halo=w in ((0, 1, 0), (1, 0, 1)))
