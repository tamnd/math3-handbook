"""F1, Chapter 8, fig:euclid-rectangle. Euclid's algorithm cuts a rectangle into squares.

From an a by b rectangle with a >= b, cut off as many b by b squares as fit; what is left is a b by r rectangle with r
the remainder of a by b. Repeat until no rectangle is left. The side of the last square is gcd(a, b), and that square
tiles each of the squares before it. (a) 30 by 12: two squares of side 12, then two of side 6, so gcd(30, 12) = 6.
(b) 21 by 13: squares of sides 13, 8, 5, 3, 2, 1, 1, so gcd(21, 13) = 1. The method: the program cuts the squares
by the rule, checks that they cover the rectangle without overlap, and checks the last side against math.gcd.
"""

import math

from mhb.figlib import figure


def cut(w, h):
    """Squares (x, y, s) that the algorithm cuts from the w by h rectangle at the origin."""
    out, x, y = [], 0, 0
    while w and h:
        if w >= h:
            for _ in range(w // h):
                out.append((x, y, h)); x += h
            w %= h
        else:
            for _ in range(h // w):
                out.append((x, y, w)); y += w
            h %= w
    return out


SQ = {}
for w, h in ((30, 12), (21, 13)):
    sq = cut(w, h)
    cells = [(x + i, y + j) for (x, y, s) in sq for i in range(s) for j in range(s)]
    assert len(cells) == len(set(cells)) == w * h
    assert sq[-1][2] == math.gcd(w, h)
    SQ[(w, h)] = sq
assert [s for _, _, s in SQ[(30, 12)]] == [12, 12, 6, 6]
assert [s for _, _, s in SQ[(21, 13)]] == [13, 8, 5, 3, 2, 1, 1]

ALT = ("Two rectangles cut into squares. The first, 30 by 12, holds two squares of side 12 and two of side 6. The "
       "second, 21 by 13, holds squares of sides 13, 8, 5, 3, 2, 1 and 1, which get smaller in a spiral.")


def draw(c, w, h):
    sq = SQ[(w, h)]
    last = sq[-1][2]
    for k, (x, y, s) in enumerate(sq):
        fill = "accent!45" if s == last else ("accent!12" if k % 2 == 0 else None)
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="ink", width=0.7)
        if s >= 2:
            c.label((x + s / 2, y + s / 2), str(s), pos="center", size="small" if s >= 5 else "scriptsize")


@figure("f1-euclid-rectangle", size=(5.3, 1.45), panels=2, ratios=(30, 21), alt=ALT)
def rect(a, b):
    draw(a, 30, 12)
    a.caption = r"$30 \times 12$: $\gcd = 6$"
    draw(b, 21, 13)
    b.caption = r"$21 \times 13$: $\gcd = 1$"
