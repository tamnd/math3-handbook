"""A7, Chapter 1, fig:prsp-correspondence. Five radical ideals of k[x, y] and their closed sets, in reverse order.

Top row: the ideals (0), (xy), (x), (x, y), (1). Bottom row: their zero sets in the real plane: the plane, the two
axes, the line x = 0, the origin, the empty set. The program computes the zero sets on a grid of sample points and
checks that each is inside the one before, strictly, so the order is reversed.
"""

from mhb.figlib import FULL, figure, tint

IDEALS = [("(0)", []), ("(xy)", [lambda x, y: x * y]), ("(x)", [lambda x, y: x]),
          ("(x, y)", [lambda x, y: x, lambda x, y: y]), ("(1)", [lambda x, y: 1])]
GRID = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
ZEROS = [frozenset(p for p in GRID if all(g(*p) == 0 for g in gens)) for _, gens in IDEALS]
assert all(b < a for a, b in zip(ZEROS, ZEROS[1:]))
assert ZEROS[2] == {(0, j) for j in range(-3, 4)} and ZEROS[3] == {(0, 0)} and ZEROS[4] == frozenset()

ALT = ("Two rows of five. Top row: the ideals (0), (xy), (x), (x, y) and (1), joined by the sign 'is contained in'. "
       "Bottom row, under each ideal, its closed set in a small square: the whole square shaded, the two axes, the "
       "vertical axis, a dot at the centre, and an empty square, joined by the sign 'contains'.")

COL = "accent"
S, GAP = 0.45, 1.25


@figure("a7-prsp-correspondence", size=(FULL, 1.7), alt=ALT)
def correspondence(c):
    for i, (name, _) in enumerate(IDEALS):
        x = i * GAP
        c.label((x, 1.05), name, pos="center", size="footnotesize")
        c.polygon([(x - S, -S), (x + S, -S), (x + S, S), (x - S, S)], color="muted", width=0.5)
        if i < 4:
            c.label((x + GAP / 2, 1.05), r"\subset", pos="center", size="footnotesize")
            c.label((x + GAP / 2, 0), r"\supset", pos="center", size="footnotesize")
    c.region([(-S, -S), (S, -S), (S, S), (-S, S)], color=COL, k=0.7)
    x = GAP
    c.curve([(x - S, 0), (x + S, 0)], color=COL)
    c.curve([(x, -S), (x, S)], color=COL)
    x = 2 * GAP
    c.curve([(x, -S), (x, S)], color=COL)
    c.point((3 * GAP, 0), color=COL)
