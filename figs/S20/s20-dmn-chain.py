"""S20, Chapter 8, fig:dmn-chain (02-dmn-principle.md).

Five rounded boxes P(1), ..., P(5) at x = 0, 2, 4, 6, 8, then the dots, joined by arrows (the implications). The
first box is dark (the base case). A brace under the first box says "base case";
a brace over all the arrows says "induction step: every arrow".
"""
from mhb.figlib import FULL, figure

XS = [2.0 * i for i in range(5)]
BW, BH = 1.0, 0.6
assert all(XS[i + 1] - XS[i] - BW > 0.8 for i in range(4))


@figure("s20-dmn-chain", size=(FULL, 1.1), alt="Five boxes in a row with the statements P of 1 to P of 5 and then three dots, joined by arrows. The first box is dark and a brace below it says base case. A brace over all the arrows says induction step, every arrow.")
def chain(c):
    for i, x in enumerate(XS):
        c.rounded_rect(x, 0, x + BW, BH, 0.12, color="ink", fill=None)
        if i == 0:
            c.region([(x, 0), (x + BW, 0), (x + BW, BH), (x, BH)], color="accent", k=0.55)
        else:
            c.region([(x, 0), (x + BW, 0), (x + BW, BH), (x, BH)], color="accent", k=0.9)
        c.label((x + BW / 2, BH / 2), f"P({i + 1})", pos="center")
        nxt = XS[i + 1] if i < 4 else XS[4] + 2.0
        c.arrow((x + BW + 0.1, BH / 2), (nxt - 0.1, BH / 2), color="ink")
    c.label((XS[4] + 2.0 + 0.3, BH / 2), r"\cdots", pos="center")
    c.brace((XS[0] + BW, -0.1), (XS[0], -0.1), r"\text{base case}", size="footnotesize")
    c.brace((XS[0] + BW + 0.1, BH + 0.15), (XS[4] + 1.9, BH + 0.15), r"\text{induction step: every arrow}",
            size="footnotesize")
