"""P1, Chapter 2, fig:cp-pairwise-independent. Three events of two coins that are pairwise but not mutually independent.

Each panel shows the four outcomes HH, HT, TH, TT of two fair coins as a 2 by 2 grid, and shades one event: (a) A, the
first coin is a head; (b) B, the second coin is a head; (c) C, the coins agree. The outcome HH, which all three
events share, has a dark outline. The program checks that each pair meets in one outcome, so P = 1/4 = (1/2)(1/2),
and that the triple meets in one outcome too, so P = 1/4 and not 1/8.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

OUT = ["HH", "HT", "TH", "TT"]
EV = {"A": {w for w in OUT if w[0] == "H"}, "B": {w for w in OUT if w[1] == "H"},
      "C": {w for w in OUT if w[0] == w[1]}}


def P(s):
    return Fraction(len(s), 4)


assert all(P(EV[x] & EV[y]) == P(EV[x]) * P(EV[y]) == Fraction(1, 4) for x, y in combinations("ABC", 2))
assert P(EV["A"] & EV["B"] & EV["C"]) == Fraction(1, 4) != P(EV["A"]) * P(EV["B"]) * P(EV["C"])

POS = {"HH": (0, 1), "HT": (1, 1), "TH": (0, 0), "TT": (1, 0)}

ALT = ("Three panels, each a 2 by 2 grid of the outcomes HH, HT, TH and TT. In the first, HH and HT are shaded: the "
       "first coin is a head. In the second, HH and TH: the second coin is a head. In the third, HH and TT: the "
       "coins agree. HH has a dark outline in all three.")


@figure("p1-pairwise-independent", size=(FULL, 1.75), panels=3, alt=ALT)
def pairwise(*cs):
    for c, name, words in zip(cs, "ABC", ["first coin a head", "second coin a head", "the coins agree"]):
        for w, (x, y) in POS.items():
            on = w in EV[name]
            g = 0.06
            c.polygon([(x + g, y + g), (x + 1 - g, y + g), (x + 1 - g, y + 1 - g), (x + g, y + 1 - g)],
                      fill=tint("accent", 0.6) if on else "white", color="ink" if w == "HH" else "muted",
                      width=style.CURVE if w == "HH" else style.GRID)
            c.text((x + 0.5, y + 0.5), w, size="footnotesize")
        c.caption = f"${name}$: {words}"
