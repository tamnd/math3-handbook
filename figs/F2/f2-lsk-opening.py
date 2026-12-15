"""F2, Chapter 8, fig:lsk-opening. A model of the true sentences of arithmetic with an element c above all numerals
(top row), and a model in N of the finite part {0 < c, 1 < c, 2 < c} with c = 3 (bottom row).

The program checks that c = 3 satisfies the three sentences of the finite part in N, and that it does not satisfy
3 < c, so the next finite part needs a larger value.
"""

from mhb.figlib import FULL, figure

PART = [0, 1, 2]
C = 3
assert all(n < C for n in PART) and not (3 < C)

ALT = ("Two rows of points. Top row, labelled M: points for the numerals 0 bar, 1 bar, 2 bar and so on up to 5 bar, then "
       "dots, then far to the right an accent point c above all numerals. Bottom row, labelled N: the numbers 0 to 6, "
       "with the point 3 marked in accent as c equal to 3. A note says that this is a model of the finite part "
       "0 bar less than c, 1 bar less than c, 2 bar less than c.")

H_IN = 1.45


@figure("f2-lsk-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx = 1.3, 1.0
    y1, y2 = H - 0.75, 0.75
    c.label((0.1, y1), r"\mathfrak{M}", pos="right", size="small", gap=0)
    c.segment((x0 - 0.3, y1), (W - 0.3, y1), color="light", width=0.4)
    for k in range(6):
        c.point((x0 + k * dx, y1), label=rf"\bar{{{k}}}", pos="above")
    c.label((x0 + 6 * dx, y1), r"\dots", pos="center", size="small")
    c.point((W - 1.2, y1), label=r"c", pos="above", color="accent")
    c.text((W - 1.2, y1 - 0.45), "above all numerals", size="footnotesize", color="accent")
    c.label((0.1, y2), r"\mathbb{N}", pos="right", size="small", gap=0)
    c.segment((x0 - 0.3, y2), (x0 + 6.3 * dx, y2), color="light", width=0.4)
    for k in range(7):
        col = "accent" if k == C else "ink"
        c.point((x0 + k * dx, y2), label=rf"{k}", pos="below", color=col)
    c.label((x0 + C * dx, y2), r"c = 3", pos="above", size="footnotesize", color="accent")
    c.text((x0 + 7.0 * dx, y2 + 0.05), "model of", pos="right", size="footnotesize", color="muted")
    c.label((x0 + 7.0 * dx, y2 - 0.4), r"\{\bar{0} < c, \bar{1} < c, \bar{2} < c\}", pos="right",
            size="footnotesize", color="muted", gap=0)
