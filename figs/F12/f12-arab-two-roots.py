"""F12, Chapter 6, fig:arab-two-roots. The figure of al-Khwarizmi for x^2 + 21 = 10x (Rosen 1831, pp. 16-18), with his
letters. The square AD has side x = 3, and the rectangle HB has area 21, so HC = 10. G is the middle of HC, and the
square MKTN on TK = 5 has area 25. The rectangle MR equals TA, so the square KR is 25 - 21 = 4, with side RG = 2.
Then AC = 5 - 2 = 3. The program checks these areas."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

B, C, X = 10.0, 21.0, 3.0
P = {"N": (0, 0), "T": (5, 0), "B": (7, 0), "D": (10, 0), "H": (0, 3), "R": (3, 3), "G": (5, 3), "A": (7, 3),
     "C": (10, 3), "M": (0, 5), "L": (3, 5), "K": (5, 5)}


def area(p, q):
    return abs(P[p][0] - P[q][0]) * abs(P[p][1] - P[q][1])


assert math.isclose(X * X + C, B * X)
assert area("A", "D") == X * X and area("H", "B") == C and P["C"][0] - P["H"][0] == B
assert P["G"][0] == (P["H"][0] + P["C"][0]) / 2 and area("M", "T") == (B / 2) ** 2
assert area("M", "R") == area("T", "A") and area("K", "R") == (B / 2) ** 2 - C
RG = math.sqrt(area("K", "R"))
assert RG == P["G"][0] - P["R"][0] == 2 and P["C"][0] - P["A"][0] == B / 2 - RG == X
assert P["C"][0] - P["R"][0] == B / 2 + RG == 7

ALT = ("A rectangle 10 wide and 3 high, with its upper left corner H and upper right corner C. Its right part, from A "
       "and B to C and D, is a square marked x squared. Its left part, the rectangle from H and N to A and B, is "
       "shaded and has area 21. G is the middle of HC, and a square MKTN of side 5 stands on the lower left. Inside "
       "it, at the top right, the small square LKGR of side 2 is tinted, and the strip MLRH is shaded like the strip "
       "TGAB, because the two are equal.")


@figure("f12-arab-two-roots", size=(4.25, 2.2), aspect="equal", alt=ALT)
def draw(cv):
    def r(*names):
        return [P[n] for n in names]

    cv.region(r("H", "N", "B", "A"), color="series2")
    cv.region(r("M", "L", "R", "H"), color="series2")
    cv.region(r("A", "B", "D", "C"), color="series1")
    cv.region(r("L", "K", "G", "R"), color="series3")
    cv.polygon(r("H", "N", "D", "C"), color="ink", width=style.CURVE)
    cv.polygon(r("M", "K", "T", "N"), color="ink", width=style.VECTOR)
    cv.segment(P["A"], P["B"], color="ink", width=style.VECTOR)
    cv.segment(P["L"], P["R"], color="ink", width=style.VECTOR)
    cv.segment(P["G"], P["T"], color="ink", width=style.VECTOR)
    cv.label((8.5, 1.5), "x^2", pos="center")
    cv.label((4, 4), "4", pos="center")
    for n, pos in (("N", "below"), ("T", "below"), ("B", "below"), ("D", "below"), ("H", "left"),
                   ("R", "below left"), ("G", "below right"), ("A", "above"), ("C", "right"), ("M", "left"),
                   ("L", "above"), ("K", "above right")):
        cv.point(P[n], n, pos=pos)
