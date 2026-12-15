"""D1, Chapter 15, fig:sample-space-dice. The 36 outcomes of a roll of a red and a blue die.

The cell in column b and row r is the outcome (r, b): r on the red die, b on the blue die. The six cells with
r + b = 7 are shaded, and the six cells with r = 6 sit in a frame. The method: the program lists the 36 pairs, checks
that 6 of them have the sum 7 and 6 have r = 6, and that the two events meet in the one cell (6, 1).
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, style, tint

PAIRS = [(r, b) for r in range(1, 7) for b in range(1, 7)]
SEVEN = [(r, b) for r, b in PAIRS if r + b == 7]
RED6 = [(r, b) for r, b in PAIRS if r == 6]
assert len(PAIRS) == 36 and len(SEVEN) == 6 and len(RED6) == 6
assert Fraction(len(SEVEN), len(PAIRS)) == Fraction(1, 6)
assert set(SEVEN) & set(RED6) == {(6, 1)}

S = 0.42  # the side of a cell

ALT = ("A six by six grid of cells. The columns are the numbers 1 to 6 of the blue die, the rows the numbers 1 to 6 of "
       "the red die, with 1 at the bottom. The six cells on the diagonal from the top left to the bottom right, where "
       "the sum is 7, are shaded. The top row, where the red die shows 6, has a thick frame.")


def corner(r, b):
    return ((b - 1) * S, (r - 1) * S)


@figure("d1-sample-space-dice", size=(WIDE, 2.6), alt=ALT)
def dice(c):
    for r, b in PAIRS:
        x, y = corner(r, b)
        fill = tint("accent", 0.55) if r + b == 7 else None
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=fill, color="muted", width=style.GRID)
        c.label((x + S / 2, y + S / 2), f"{r}{b}", pos="center", size="tiny", math=False)
    c.polygon([(0, 5 * S), (6 * S, 5 * S), (6 * S, 6 * S), (0, 6 * S)], color="ink", width=1.4)
    for k in range(1, 7):
        c.label(((k - 0.5) * S, 0), str(k), pos="below", size="footnotesize", gap=3)
        c.label((0, (k - 0.5) * S), str(k), pos="left", size="footnotesize", gap=3)
    c.text((3 * S, -0.38), "blue die", pos="center", size="footnotesize")
    c.text((-0.32, 3 * S), "red die", pos="left", size="footnotesize")
    c.text((6 * S + 0.15, 5.5 * S), "red die shows 6", pos="right", size="footnotesize")
    c.text((6 * S + 0.15, 2.5 * S), "shaded: sum is 7", pos="right", size="footnotesize")
