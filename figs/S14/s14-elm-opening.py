"""S14, Chapter 8, fig:elm-opening. The equations x + y = 10 and x - y = 4 written one under the other and added:
y and -y cancel, and the sum is 2x = 14."""

from mhb.figlib import FULL, figure

COLS = [0.0, 0.5, 0.95, 1.4, 1.85, 2.4]   # sign, x term, operation, y term, equals, right side
ROWS = [
    ["", "x", "+", "y", "=", "10"],
    ["+", "x", "-", "y", "=", "4"],
    ["", "2x", "", "", "=", "14"],
]
DY = 0.5


@figure("s14-elm-opening", size=(FULL * 0.5, 1.5), alt="A sum written in columns. The first row is x + y = 10. The second row is + x - y = 4. The terms y and -y are struck through. Under a rule, the third row is 2x = 14. A note on the right says y + (-y) = 0.")
def opening(c):
    x, y = 7, 3
    assert x + y == 10 and x - y == 4 and 2 * x == 14
    for i, row in enumerate(ROWS):
        for j, cell in enumerate(row):
            if cell:
                c.label((COLS[j], -i * DY), cell, pos="center", size="normalsize")
    for i in (0, 1):   # strike out the y terms
        c.path([(COLS[2] - 0.12, -i * DY - 0.1), (COLS[3] + 0.12, -i * DY + 0.1)], color="accent", width=1.2)
    c.path([(COLS[0] - 0.15, -1.5 * DY), (COLS[5] + 0.25, -1.5 * DY)], color="ink", width=0.8)
    c.label((COLS[5] + 0.5, -0.5 * DY), "y + (-y) = 0", pos="right", size="small", color="accent")
