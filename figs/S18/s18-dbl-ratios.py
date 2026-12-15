"""S18, Chapter 1, fig:dbl-ratios (02-dbl-growth-factor.md).

The row 3, 6, 12, 24, 48 with the ratios (all 2) above and the differences (3, 6, 12, 24) below.
"""
from mhb.figlib import FULL, figure

row = [3 * 2 ** k for k in range(5)]
ratios = [row[k + 1] / row[k] for k in range(4)]
diffs = [row[k + 1] - row[k] for k in range(4)]
assert ratios == [2, 2, 2, 2] and diffs == [3, 6, 12, 24]
DX = 2.0


@figure("s18-dbl-ratios", size=(FULL * 0.9, 1.3), alt="The numbers 3, 6, 12, 24 and 48 in a row. Arrows above join each number to the next and are all marked times 2. Arrows below are marked plus 3, plus 6, plus 12 and plus 24.")
def ratio_row(c):
    for k, v in enumerate(row):
        c.label((k * DX, 0), str(v), pos="center")
    for k in range(4):
        x = k * DX
        c.arrow((x + 0.35, 0.3), (x + DX - 0.35, 0.3), color="accent", label=r"\times 2", pos="above", at=0.5)
        c.arrow((x + 0.35, -0.3), (x + DX - 0.35, -0.3), color="muted", label=f"+{diffs[k]}", pos="below", at=0.5)
    c.text((-1.0, 0.45), "ratios", pos="left", size="footnotesize", color="accent")
    c.text((-1.0, -0.45), "differences", pos="left", size="footnotesize", color="muted")
