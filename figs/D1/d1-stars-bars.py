"""D1, Chapter 2, fig:stars-bars. Boxes of 6 donuts of 4 kinds as rows of 6 stars and 3 bars.

Each row is a word of 9 places, a star for each donut and a bar between two kinds, with the multiplicities of the box
and the places of the bars at the right. The method: the program builds the word of each box from its multiplicities,
reads the multiplicities back from the word, and checks that the bars are at the places shown; it also counts all
words with 3 bars among 9 places and all solutions of x1 + x2 + x3 + x4 = 6, and checks that both are 84.
"""

from itertools import combinations, product
from math import comb

from mhb.figlib import WIDE, figure, tint

BOXES = [(2, 0, 1, 3), (1, 2, 2, 1), (0, 3, 0, 3)]


def word(xs):
    return "|".join("*" * x for x in xs)


def back(w):
    return tuple(len(part) for part in w.split("|"))


for xs in BOXES:
    assert len(word(xs)) == 9 and back(word(xs)) == xs
assert [i + 1 for i, s in enumerate(word(BOXES[0])) if s == "|"] == [3, 4, 6]
SOLUTIONS = sum(1 for xs in product(range(7), repeat=4) if sum(xs) == 6)
assert SOLUTIONS == len(list(combinations(range(9), 3))) == comb(9, 3) == 84

ALT = ("Three rows of nine places, numbered 1 to 9 at the top. Row 1: star, star, bar, bar, star, bar, star, star, "
       "star, with (2, 0, 1, 3) and bars at 3, 4, 6 on the right. Row 2: star, bar, star, star, bar, star, star, "
       "bar, star, with (1, 2, 2, 1) and bars at 2, 5, 8. Row 3: bar, star, star, star, bar, bar, star, star, "
       "star, with (0, 3, 0, 3) and bars at 1, 5, 6.")

DX = 0.3            # between two places
DY = 0.45           # between two rows


def bars(xs):
    return [i + 1 for i, s in enumerate(word(xs)) if s == "|"]


@figure("d1-stars-bars", size=(WIDE, 1.9), alt=ALT)
def stars(c):
    for k in range(9):
        c.label((k * DX, 0.32), str(k + 1), pos="center", color="muted", size="footnotesize")
    for r, xs in enumerate(BOXES):
        y = -r * DY
        c.rounded_rect(-0.18, y - 0.17, 8 * DX + 0.18, y + 0.17, 0.06, color=None, fill=tint("muted", 0.9))
        for k, s in enumerate(word(xs)):
            if s == "*":
                c.label((k * DX, y), r"\bigstar", pos="center", color="accent")
            else:
                c.segment((k * DX, y - 0.13), (k * DX, y + 0.13), color="ink", width=1.6)
        c.label((8 * DX + 0.35, y), "(" + ",".join(map(str, xs)) + ")", pos="right", size="footnotesize")
        c.label((8 * DX + 1.55, y), r"\{" + ",".join(map(str, bars(xs))) + r"\}", pos="right", size="footnotesize")
    c.text((8 * DX + 0.35, 0.32), "box", pos="right")
    c.text((8 * DX + 1.55, 0.32), "bars", pos="right")
