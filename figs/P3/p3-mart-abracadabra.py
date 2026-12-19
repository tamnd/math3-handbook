"""P3, Chapter 10, fig:mart-abracadabra. The casino of gamblers at the time ABRACADABRA first appears.

The panel draws the last eleven letters, ABRACADABRA, at the times tau - 10, ..., tau. A gambler arrives before
each letter, stakes 1 on it at the fair odds 26 to 1, and stakes all the winnings on each next letter of the word
in turn. At time tau three gamblers still hold money: the one who came at tau - 10 holds 26^11, the one at tau - 3
holds 26^4, and the one at tau holds 26. The program checks that these are the lengths j where the first j
letters equal the last j letters.
"""

from mhb.figlib import FULL, figure

W = "ABRACADABRA"
OVER = [j for j in range(1, len(W) + 1) if W[:j] == W[-j:]]
assert OVER == [1, 4, 11]

ALT = ("One panel. The letters A B R A C A D A B R A in a row of boxes, with the times under them. Three brackets "
       "above the row cover the whole word, the last four letters and the last letter, with the holdings 26 to the "
       "power 11, 26 to the power 4 and 26 of the three gamblers who still hold money.")


@figure("p3-mart-abracadabra", size=(FULL, 1.7), panels=1, aspect="auto", alt=ALT)
def casino(a):
    a.view(-1.6, 12.6, -1.2, 4.2)
    for i, c in enumerate(W):
        a.rounded_rect(i + 0.08, 0, i + 0.92, 0.9, 0.1, color="muted", width=0.6)
        a.label((i + 0.5, 0.45), r"\mathrm{" + c + "}", pos="center", size="small")
        t = r"\tau" if i == 10 else r"\tau - " + str(10 - i)
        a.label((i + 0.5, 0), t, pos="below", size="tiny")
    for j, (y, col) in zip(OVER[::-1], [(3.4, "series1"), (2.4, "series2"), (1.4, "series3")]):
        x0 = len(W) - j
        a.segment((x0 + 0.1, y), (len(W) - 0.1, y), color=col, width=1.0)
        a.segment((x0 + 0.1, y), (x0 + 0.1, y - 0.3), color=col, width=1.0)
        a.segment((len(W) - 0.1, y), (len(W) - 0.1, y - 0.3), color=col, width=1.0)
        a.label((len(W), y), "26^{" + str(j) + "}" if j > 1 else "26", pos="right", size="footnotesize", color=col)
