"""F5, Chapter 9, fig:ginc-opening. Two routes to incompleteness, the route of F2 and the route of this chapter.

The top row is the route of F2 Chapter 11: the beta function, representability, the diagonal lemma and the sentence
G_T. The bottom row is the route of this chapter: Sigma_1 definitions of c.e. sets, Sigma_1-completeness and the
inseparable sets of Chapter 8. Both rows end at the box for Rosser's form of the first theorem. The program checks
that each row has three boxes before the common end.
"""

from f5kit import box

from mhb.figlib import FULL, figure

TOP = [r"\beta \text{ function}", r"\text{representability}", r"\text{diagonal lemma}"]
BOTTOM = [r"\text{c.e.} = \Sigma_1", r"\Sigma_1\text{-completeness}", r"\text{inseparable sets}"]
assert len(TOP) == len(BOTTOM) == 3

ALT = ("Two rows of three boxes joined by arrows. The top row, marked F2: beta function, representability, diagonal "
       "lemma, then the sentence I am not provable. The bottom row, marked Chapter 9: c.e. equals Sigma_1, "
       "Sigma_1-completeness, inseparable sets. Both rows lead to one box on the right: Rosser's form of the first "
       "theorem.")

W, GAP = 2.5, 0.45   # wide enough for the Vietnamese labels


@figure("f5-ginc-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    c.view(-1.3, 12.3, -1.75, 1.15)
    for row, y, name in ((TOP, 0.45, r"\text{F2}"), (BOTTOM, -1.05, r"\text{Chapter 9}")):
        c.label((-0.15, y), name, pos="left", size="scriptsize", color="muted")
        for i, t in enumerate(row):
            x0 = i * (W + GAP)
            box(c, x0, y - 0.3, x0 + W, y + 0.3, t, size="scriptsize", math=True)
            if i:
                c.arrow((x0 - GAP + 0.05, y), (x0 - 0.05, y), width=0.5)
    end = 3 * (W + GAP)
    box(c, end - 0.1, 0.15, end + 3.3, 0.75, r"\text{I am not provable}", size="scriptsize", math=True)
    c.arrow((end - GAP + 0.05, 0.45), (end - 0.15, 0.45), width=0.5)
    box(c, end + 0.5, -1.4, end + W + 0.8, -0.7, r"\text{Rosser's form}", accent=True, size="scriptsize", math=True)
    c.arrow((end + 1.3, 0.15), (end + 1.95, -0.68), width=0.5, color="accent")
    c.arrow((end - GAP + 0.05, -1.05), (end + 0.45, -1.05), width=0.5, color="accent")
