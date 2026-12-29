"""D9, Chapter 9, fig:gsip-replace. The hybrid vectors of the replacement method for n = 5: the row t is
Z^(t) = (Y_1, ..., Y_t, X_{t+1}, ..., X_n), from Z^(0) = X down to Z^(5) = Y. The X cells are blue, the Y cells
orange, and the cell that changed from the row above has a heavy frame.

The program checks that two neighbouring rows differ in exactly one cell, the cell t, and that the first row is all
X and the last row all Y.
"""

from mhb.figlib import figure, style

N = 5


def row(t):
    return ["Y" if i <= t else "X" for i in range(1, N + 1)]


assert row(0) == ["X"] * N and row(N) == ["Y"] * N
for t in range(1, N + 1):
    diff = [i + 1 for i, (a, b) in enumerate(zip(row(t - 1), row(t))) if a != b]
    assert diff == [t]

GAP = 0.12

ALT = ("Six rows of five boxes. The top row has the boxes X_1 to X_5 and the bottom row the boxes Y_1 to Y_5. "
       "Going down one row, one more box at the left becomes a Y box, and that box has a heavy frame. The rows are "
       "named Z^(0) to Z^(5) at the left.")


@figure("d9-gsip-replace", size=(3.6, 2.6), aspect="auto", alt=ALT)
def draw(c):
    for t in range(N + 1):
        y = -t
        c.label((0.3, y + 0.5), r"Z^{(%d)}" % t, pos="left", size="footnotesize")
        for i, kind in enumerate(row(t), start=1):
            x0, x1, y0, y1 = i - 0.5 + GAP, i + 0.5 - GAP, y + GAP, y + 1 - GAP
            box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            c.region(box, color="series1" if kind == "X" else "series2", k=0.55)
            heavy = t >= 1 and i == t
            c.polygon(box, color="ink", width=style.CURVE * 1.6 if heavy else style.CTRL)
            c.label((i, y + 0.5), r"%s_%d" % (kind, i), pos="center", size="footnotesize")
