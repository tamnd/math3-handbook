"""S17, Chapter 7, fig:pdiv-synthetic (03-pdiv-synthetic.md).

Synthetic division of 2x^3 - 5x^2 + x - 4 by x - 3. The top row holds the coefficients. Each number of the bottom
row is multiplied by 3 and written under the next coefficient (the slanted arrows), and each column is added (the
down arrows). The bottom row gives the quotient 2x^2 + x + 4 and the remainder 8.
"""
from mhb.figlib import WIDE, figure

A = 3
TOP = [2, -5, 1, -4]
MID = [None]
BOT = [TOP[0]]
for c in TOP[1:]:
    MID.append(A * BOT[-1])
    BOT.append(c + MID[-1])
assert MID[1:] == [6, 3, 12] and BOT == [2, 1, 4, 8]
for x in range(-4, 5):
    assert 2 * x**3 - 5 * x**2 + x - 4 == (x - 3) * (2 * x * x + x + 4) + 8

W, H = 1.3, 0.8


@figure("s17-pdiv-synthetic", size=(WIDE, 2.2), alt="A table of three rows. On the left stands 3. The top row reads 2, minus 5, 1, minus 4. The middle row reads 6, 3, 12, each under a coefficient. Below a line, the bottom row reads 2, 1, 4 and, in a box, 8. Slanted arrows go from each bottom number to the middle number of the next column, and one down arrow goes through the first column.")
def table(c):
    c.label((-0.75, 0), str(A), pos="center")
    c.segment((-0.4, 0.4), (-0.4, -1.3), width=0.6)
    c.segment((-0.4, -1.3), (3 * W + 0.5, -1.3), width=0.6)
    for i in range(4):
        x = i * W
        c.label((x, 0), str(TOP[i]), pos="center")
        if MID[i] is not None:
            c.label((x, -H), str(MID[i]), pos="center", color="muted")
            c.path([((i - 1) * W + 0.3, -2 * H - 0.1), (x - 0.3, -H - 0.1)], color="muted", width=0.5, arrow="->")
        else:
            c.path([(x, -0.3), (x, -2 * H)], color="muted", width=0.5, arrow="->")
        col = "accent" if i == 3 else "ink"
        c.label((x, -2 * H - 0.25), str(BOT[i]), pos="center", color=col)
    c.polygon([(3 * W - 0.38, -2 * H - 0.6), (3 * W + 0.38, -2 * H - 0.6), (3 * W + 0.38, -2 * H + 0.1),
               (3 * W - 0.38, -2 * H + 0.1)], color="accent", width=0.6)
    c.label((-0.2, -2 * H - 1.0), "\\text{quotient } 2x^2 + x + 4", pos="right", size="footnotesize", color="muted")
    c.text((3 * W, -2 * H - 1.0), "remainder", pos="center", size="footnotesize", color="accent")
