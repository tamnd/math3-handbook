"""C5, Chapter 1, fig:dmx-table. The first five rows of the 342 by 4 penguin matrix, with one row (a bird) and one
column (a variable) shaded. The program checks the five rows against the file: (39.1, 18.7, 181, 3750), (39.5, 17.4,
186, 3800), (40.3, 18.0, 195, 3250), (36.7, 19.3, 193, 3450) and (39.3, 20.6, 190, 3650). The fourth bird of the
file lacks all four measurements, so these are birds 1, 2, 3, 5 and 6 of the file."""

import numpy as np

from _dmx import penguins, read
from mhb.figlib import WIDE, figure, tint


X, SP = penguins()
FIRST = [(39.1, 18.7, 181, 3750), (39.5, 17.4, 186, 3800), (40.3, 18.0, 195, 3250), (36.7, 19.3, 193, 3450),
         (39.3, 20.6, 190, 3650)]
assert np.array_equal(X[:5], np.array(FIRST))
assert read("penguins.csv")[1][3][2:6] == ["NA"] * 4
HEAD = ["bill length", "bill depth", "flipper", "body mass"]
UNITS = ["mm", "mm", "mm", "g"]
CW, RH = 1.25, 0.32           # the width of a column and the height of a row
X0 = 1.3                      # the left edge of the first column

ALT = ("A table with four columns headed bill length, bill depth, flipper and body mass, and five rows of numbers, "
       "the first five complete birds, then a row of dots and the word 342 rows. Row 2 is shaded and marked one "
       "bird. The column flipper is shaded and marked one variable.")


def fmtv(v, j):
    return f"{v:.1f}" if j < 2 else f"{v:.0f}"


@figure("c5-dmx-table", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def table(c):
    top = 0.0
    nrow = 6
    c.region([(X0, top - 2 * RH), (X0 + 4 * CW, top - 2 * RH), (X0 + 4 * CW, top - RH), (X0, top - RH)],
             color="accent", k=0.8)
    c.path([(X0 + 2 * CW, top + 2 * RH), (X0 + 3 * CW, top + 2 * RH), (X0 + 3 * CW, top - nrow * RH),
            (X0 + 2 * CW, top - nrow * RH)], color=None, closed=True, fill=tint("muted", 0.8), layer=1)
    for j in range(4):
        c.text((X0 + (j + 0.5) * CW, top + 1.45 * RH), HEAD[j], size="footnotesize")
        c.text((X0 + (j + 0.5) * CW, top + 0.6 * RH), f"({UNITS[j]})", size="scriptsize", color="muted")
    c.segment((X0, top), (X0 + 4 * CW, top), color="ink", width=0.5)
    for i, row in enumerate(FIRST):
        y = top - (i + 0.5) * RH
        c.label((X0 - 0.1, y), f"x_{{{i + 1}}}^{{\\mathsf T}}", pos="left", size="footnotesize")
        for j, v in enumerate(row):
            c.text((X0 + (j + 0.5) * CW, y), fmtv(v, j), size="footnotesize")
    y = top - 5.5 * RH
    for j in range(4):
        c.label((X0 + (j + 0.5) * CW, y), r"\vdots", pos="center", size="footnotesize")
    c.segment((X0, top - nrow * RH), (X0 + 4 * CW, top - nrow * RH), color="ink", width=0.5)
    c.text((X0 + 0.9 * CW, top - nrow * RH - 0.22), "342 rows, 4 columns", size="footnotesize", color="muted")
    c.arrow((X0 + 4 * CW + 0.65, top - 1.5 * RH), (X0 + 4 * CW + 0.08, top - 1.5 * RH), color="accent", width=0.6)
    c.text((X0 + 4 * CW + 0.68, top - 1.5 * RH), "a row: one bird", pos="right", size="footnotesize",
           color="accent")
    c.arrow((X0 + 2.5 * CW, top - nrow * RH - 0.65), (X0 + 2.5 * CW, top - nrow * RH - 0.05), color="ink",
            width=0.6)
    c.text((X0 + 2.5 * CW, top - nrow * RH - 0.75), "a column: one variable", pos="below", size="footnotesize",
           color="ink")
