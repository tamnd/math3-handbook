"""D7, Chapter 9, fig:capm-monomials. The exponents of one monomial for n = 6: three rows for the points x, y, z and six columns
for the coordinates. Checked: all exponents are at most 2, the total degree is 12 = 2n, and the shaded row has degree 3, which
is at most 2n/3 = 4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

N = 6
ROWS = {"x": (2, 0, 1, 1, 0, 1), "y": (0, 0, 1, 0, 2, 0), "z": (0, 2, 0, 1, 0, 1)}
SUM = {k: sum(v) for k, v in ROWS.items()}
assert SUM == {"x": 5, "y": 3, "z": 4} and sum(SUM.values()) == 2 * N
assert all(0 <= e <= 2 for v in ROWS.values() for e in v) and 3 * SUM["y"] <= 2 * N
assert all(sum(ROWS[k][i] for k in ROWS) == 2 for i in range(N))  # each factor gives degree 2

ALT = ("A table with three rows x, y, z and six columns. The rows are 2 0 1 1 0 1 with the sum 5, 0 0 1 0 2 0 with the sum 3, and "
       "0 2 0 1 0 1 with the sum 4. The row of y is shaded.")


@figure("d7-capm-monomials", size=(FULL, 1.5), aspect="auto", alt=ALT)
def draw(c):
    c.region([(0, 1), (N, 1), (N, 2), (0, 2)], color="accent", k=style.REGION_STRONG)
    for i in range(4):
        c.segment((0, i), (N, i), color="muted", width=style.CTRL)
    for i in range(N + 1):
        c.segment((i, 0), (i, 3), color="muted", width=style.CTRL)
        if i < N:
            c.label((i + 0.5, 3.4), str(i + 1), pos="center", color="muted", size="footnotesize")
    for r, (k, v) in enumerate(ROWS.items()):
        y = 2.5 - r
        c.label((-0.4, y), k, pos="center")
        for i, e in enumerate(v):
            c.label((i + 0.5, y), str(e), pos="center")
        c.label((N + 0.6, y), "%d" % SUM[k], pos="center", color="accent" if k == "y" else "ink")
    c.label((N + 0.6, 3.4), r"\mathrm{degree}", pos="center", color="muted", size="footnotesize")
