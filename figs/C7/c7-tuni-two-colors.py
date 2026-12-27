"""C7, Chapter 7, fig:tuni-two-colors. Five rows of the matrix of the shifts in two colors, and their difference.

The program builds the matrix, gives the chosen rows the signs +, -, +, -, + and computes the difference."""

from mhb.figlib import WIDE, figure, tint

SHIFTS = [(1, 4), (3, 6), (5, 8), (1, 2), (4, 5), (6, 8)]
A = {h: [int(a <= h <= b) for a, b in SHIFTS] for h in range(1, 9)}
SIGN = {1: 1, 3: -1, 4: 1, 6: -1, 7: 1}
DIFF = [sum(s * A[h][j] for h, s in SIGN.items()) for j in range(6)]
assert DIFF == [1, -1, 0, 1, 1, 0]

ALT = ("Five rows of the matrix with the columns A to F. The rows of the hours 1, 4 and 7 have a plus sign and filled squares for the ones. The "
       "rows of the hours 3 and 6 have a minus sign and empty squares with a thick border for the ones. In each column the two kinds take turns. "
       "The last line has the differences 1, -1, 0, 1, 1, 0.")


@figure("c7-tuni-two-colors", size=(WIDE, 2.3), alt=ALT)
def two_colors(c):
    c.view(-3.2, 7.2, -1.5, 5.9)
    for j, name in enumerate("ABCDEF"):
        c.label((j + 0.5, 5.45), name, pos="center", size="footnotesize", color="muted")
    c.text((-2.0, 5.45), "hour", pos="center", size="footnotesize", color="muted")
    for i, (h, s) in enumerate(SIGN.items()):
        y = 4.5 - i
        c.label((-2.0, y), str(h), pos="center")
        c.label((-0.7, y), "+" if s > 0 else "-", pos="center", color="accent" if s > 0 else "ink")
        for j, v in enumerate(A[h]):
            if v:
                c.polygon([(j + 0.16, y - 0.34), (j + 0.84, y - 0.34), (j + 0.84, y + 0.34), (j + 0.16, y + 0.34)],
                          fill=tint("accent", 0.3) if s > 0 else "white", color="accent" if s > 0 else "ink", width=1.3)
            else:
                c.label((j + 0.5, y), "0", pos="center", color="muted", size="footnotesize")
    c.segment((-2.6, -0.25), (6.2, -0.25), color="ink", width=0.6)
    c.text((-0.5, -0.85), "difference", pos="left", size="footnotesize")
    for j, d in enumerate(DIFF):
        c.label((j + 0.5, -0.85), str(d), pos="center")
