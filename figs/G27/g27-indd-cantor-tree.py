"""G27, Chapter 5, fig:indd-cantor-tree. The binary tree of words and the alternate-digit map.

(a) The words of length 0 to 4 as the nodes of a binary tree. The node of a word w sits above the midpoint of
the interval h([w]) of the Cantor set, whose left end is the sum of 2 w_k 3^-(k+1) and whose length is 3^-L. The
bottom row shows the 16 intervals of level 4, with x scaled by 6. The path to the word 0110 and its interval are
in the accent colour. (b) The square C x C, drawn as [0, 1]^2 scaled by 2.4, with the 16 products of intervals of
level 2, and the product of the intervals of 01 and 10 in the accent colour. The program checks the interval
arithmetic with fractions, that the intervals of a level are disjoint and lie in the interval of the parent
word, and that the alternate digits of 0110 are 01 and 10.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

SX = 6.0     # x scale of panel (a)
SQ = 2.4     # side of the square of panel (b)
DY = 0.62    # height of a level of the tree


def interval(w):
    left = sum(Fraction(2 * int(d), 3 ** (k + 1)) for k, d in enumerate(w))
    return left, left + Fraction(1, 3 ** len(w))


def words(n):
    return ["".join(p) for p in product("01", repeat=n)]


for n in range(1, 5):
    ivs = sorted(interval(w) for w in words(n))
    assert all(a[1] < b[0] for a, b in zip(ivs, ivs[1:]))
    for w in words(n):
        p, q = interval(w[:-1])
        a, b = interval(w)
        assert p <= a and b <= q
assert interval("01") == (Fraction(2, 9), Fraction(1, 3)) and interval("10") == (Fraction(2, 3), Fraction(7, 9))
W = "0110"
# The arrow of panel (b) runs from (0.55, 1 + 0.08 / SQ) to the corner (1/3, 7/9) of the accent square. Where it
# crosses the top row of squares, 8/9 <= y <= 1, it stays in the gap 1/3 < x < 2/3 between two columns.
for yy in (8 / 9, 1.0):
    xx = 1 / 3 + (0.55 - 1 / 3) * (yy - 7 / 9) / (1 + 0.08 / SQ - 7 / 9)
    assert 1 / 3 + 0.05 < xx < 2 / 3 - 0.05
assert (W[0::2], W[1::2]) == ("01", "10")


def node(w):
    a, b = interval(w)
    return (float((a + b) / 2) * SX, DY * (4 - len(w)) + 0.45)


ALT = ("Two panels. On the left, a binary tree with four levels below its root. Below the leaves is a row of "
       "16 short intervals, the Cantor set at level 4; the path from the root to the leaf 0110 and its interval "
       "are highlighted. On the right, a square with a 4 by 4 pattern of small squares, the products of the "
       "Cantor intervals of level 2; the small square for 01 across and 10 up is highlighted.")


@figure("g27-indd-cantor-tree", size=(FULL * 0.95, 3.0), panels=2, ratios=(2.4, 1.0), alt=ALT)
def plot(a, b):
    for n in range(1, 5):
        for w in words(n):
            on = W.startswith(w)
            a.segment(node(w[:-1]), node(w), color="accent" if on else "muted", width=1.4 if on else 0.6)
    for n in range(0, 5):
        for w in words(n):
            a.point(node(w), color="accent" if W.startswith(w) else "ink", r=1.5)
    for w in words(4):
        p, q = interval(w)
        on = w == W
        a.segment((float(p) * SX, 0.0), (float(q) * SX, 0.0), color="accent" if on else "ink",
                  width=2.4 if on else 1.4)
    p, q = interval(W)
    a.label((float((p + q) / 2) * SX, 0.0), "[0110]", pos="below", color="accent", size="footnotesize")
    a.label(node(""), r"\varnothing", pos="above", size="footnotesize")
    a.label((node("0")[0] - 0.25, node("0")[1] + 0.3), "0", pos="center", size="footnotesize")
    a.label((node("1")[0] + 0.25, node("1")[1] + 0.3), "1", pos="center", size="footnotesize")
    a.view(-0.2, SX + 0.2, -0.55, DY * 4 + 0.75)

    b.polygon([(0, 0), (SQ, 0), (SQ, SQ), (0, SQ)], color="muted", width=0.5)
    for u in words(2):
        for v in words(2):
            x0, x1 = interval(u)
            y0, y1 = interval(v)
            sq = [(float(x0) * SQ, float(y0) * SQ), (float(x1) * SQ, float(y0) * SQ),
                  (float(x1) * SQ, float(y1) * SQ), (float(x0) * SQ, float(y1) * SQ)]
            on = (u, v) == ("01", "10")
            b.region(sq, color="accent" if on else "muted", k=0.55 if on else 0.8, edge="accent" if on else None)
    x0, x1 = interval("01")
    y0, y1 = interval("10")
    tail = (0.55 * SQ, SQ + 0.08)
    b.arrow(tail, (float(x1) * SQ, float(y1) * SQ), color="accent", width=0.8)
    b.label(tail, r"[01] \times [10]", pos="above", color="accent", size="footnotesize")
    b.label((SQ / 2, 0.0), r"C \times C", pos="below", size="footnotesize")
    b.view(-0.15, SQ + 0.15, -0.35, SQ + 0.45)
