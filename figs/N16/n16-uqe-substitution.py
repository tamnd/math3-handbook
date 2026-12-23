"""N16, Chapter 5, fig:uqe-substitution. Five steps of the substitution 0 -> 01, 1 -> 10 as rows of cells.

The program asserts that the symbol number n is the parity of the number of ones in the binary digits of n.
"""

from mhb.figlib import FULL, figure, tint

ROWS = ["0"]
for _ in range(5):
    ROWS.append("".join({"0": "01", "1": "10"}[c] for c in ROWS[-1]))
assert all(int(c) == bin(n).count("1") % 2 for n, c in enumerate(ROWS[-1])) and len(ROWS[-1]) == 32

ALT = ("Six rows of cells of the same total width, with 1, 2, 4, 8, 16 and 32 cells. White cells stand for 0 and "
       "colored cells for 1. Below a white cell there are a white and a colored cell, and below a colored cell there "
       "are a colored and a white cell.")


@figure("n16-uqe-substitution", size=(FULL, 1.9), aspect="auto", alt=ALT)
def substitution(c):
    for n, row in enumerate(ROWS):
        w, y = 32 / len(row), -1.15 * n
        for i, s in enumerate(row):
            c.polygon([(i * w, y), ((i + 1) * w, y), ((i + 1) * w, y + 0.8), (i * w, y + 0.8)],
                      fill=tint("accent", 0.35) if s == "1" else None, color="ink", width=0.5)
            if n < 5:
                c.label(((i + 0.5) * w, y + 0.4), s, pos="center", size="scriptsize")
        name = "0" if n == 0 else r"\zeta(0)" if n == 1 else rf"\zeta^{n}(0)"
        c.label((0, y + 0.4), name, pos="left", size="scriptsize", gap=4)
