"""S15, Chapter 3, fig:poly-grid.

The grid for (x^2 + 2x - 1)(x - 3): terms x^2, 2x, -1 along the top, x and -3 down the side, six cells. Like terms
lie on lines from the upper right to the lower left; the two x^2 cells are shaded.
"""
from mhb.figlib import WIDE, figure, style

TOP = [(1, 2), (2, 1), (-1, 0)]    # (coefficient, exponent)
SIDE = [(1, 1), (-3, 0)]
CELLS = [[(a * b, m + n) for (a, m) in TOP] for (b, n) in SIDE]
coef = {}
for row in CELLS:
    for a, e in row:
        coef[e] = coef.get(e, 0) + a
assert coef == {3: 1, 2: -1, 1: -7, 0: 3}
CW, RH = 1.5, 0.8


def mono(a, e):
    s = "" if a == 1 else "-" if a == -1 else str(a)
    if e == 0:
        return str(a)
    return s + ("x" if e == 1 else f"x^{e}")


@figure("s15-poly-grid", size=(WIDE, 1.7), alt="A grid with three columns headed x squared, 2x and minus 1, and two rows headed x and minus 3. The cells hold x cubed, 2x squared, minus x in the first row and minus 3x squared, minus 6x, 3 in the second row. The cells 2x squared and minus 3x squared are shaded.")
def grid(c):
    n, m = len(SIDE), len(TOP)
    for i in range(n):
        for j in range(m):
            a, e = CELLS[i][j]
            x0, y0 = j * CW, (n - 1 - i) * RH
            c.region([(x0, y0), (x0 + CW, y0), (x0 + CW, y0 + RH), (x0, y0 + RH)], color="accent",
                     k=0.8 if e == 2 else 0.97, edge="ink")
            c.label((x0 + CW / 2, y0 + RH / 2), mono(a, e), pos="center", size="footnotesize")
    for j, (a, e) in enumerate(TOP):
        c.label(((j + 0.5) * CW, n * RH + 0.25), mono(a, e), pos="center", size="footnotesize")
    for i, (a, e) in enumerate(SIDE):
        c.label((-0.35, (n - 1 - i + 0.5) * RH), mono(a, e), pos="center", size="footnotesize")
    c.label((-0.35, n * RH + 0.25), r"\times", pos="center", size="footnotesize")
    c.text((m * CW + 0.3, RH), r"$= x^3 - x^2 - 7x + 3$", pos="right", size="footnotesize")
