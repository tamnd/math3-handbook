"""F13, Chapter 9, fig:barm-parikh. A model as a line, and its part below the values of the terms at one element.
"""

from mhb.figlib import FULL, figure, tint

CUT = 7.9         # the right end of the part I in the picture
TERMS = [(1.0, "0"), (2.5, "c"), (3.6, "c + c"), (5.0, r"c \cdot c"), (6.55, r"c \cdot c \cdot c")]
BIG = [9.6, 10.9, 11.6]   # the elements y with theta(c, y)
assert all(x < CUT for x, _ in TERMS) and all(x > CUT for x in BIG)

HI = 1.6
ALT = ("A horizontal line with an arrow at its right end. Its left part lies in a pale band, which is marked I "
       "by a brace below it. In the band are five points, from the left: zero, c, c plus c, c times c, and c "
       "times c times c, and then three dots. The right edge of the band is dashed. To the right of it are three "
       "dark points, and below them stand the words y with theta of c and y. A longer brace above the whole line "
       "is marked M.")


@figure("f13-barm-parikh", size=(FULL, HI), alt=ALT)
def parikh(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.75
    c.region([(0.6, y - 0.62), (CUT, y - 0.62), (CUT, y + 0.62), (0.6, y + 0.62)])
    c.segment((CUT, y - 0.62), (CUT, y + 0.62), dash="dashed", color="accent", width=0.8)
    c.arrow((0.6, y), (W - 0.2, y), width=0.6)
    for x, t in TERMS:
        c.point((x, y))
        c.label((x, y - 0.33), t, pos="center", size="small")
    c.label((7.4, y - 0.33), r"\dots", pos="center", size="small")
    for x in BIG:
        c.point((x, y), color="accent", r=2.4)
    c.label((sum(BIG) / 3, y - 0.4), r"y \text{ with } \theta(c, y)", pos="center", size="small", color="accent")
    c.brace((CUT - 0.05, y - 0.72), (0.6, y - 0.72), "I", size="small")
    c.brace((0.6, y + 0.75), (W - 0.3, y + 0.75), "M", size="small")
