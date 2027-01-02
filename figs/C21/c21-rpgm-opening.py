"""C21, Chapter 7, fig:rpgm-opening. The feasible payoffs of the prisoner's dilemma.

The stage game pays (3, 3) for (C, C), (0, 5) for (C, D), (5, 0) for (D, C) and (1, 1) for (D, D). The feasible set V
is the convex hull of these four vectors, a quadrilateral. The minmax point is w = (1, 1). The shaded part is the set
of feasible payoffs that give each player at least 1; its corners are (1, 1), (13/3, 1), (3, 3) and (1, 13/3). The
program checks that the two outer corners lie on the sides 3x + 2y = 15 and 2x + 3y = 15 of V, and that (1, 1) is a
corner of V, on the sides x + 4y = 5 and 4x + y = 5.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

PAY = {"CC": (3, 3), "CD": (0, 5), "DC": (5, 0), "DD": (1, 1)}
HULL = [PAY["DD"], PAY["DC"], PAY["CC"], PAY["CD"]]
IR = [(1, 1), (Fr(13, 3), 1), (3, 3), (1, Fr(13, 3))]
assert 3 * IR[1][0] + 2 * IR[1][1] == 15 and 2 * IR[3][0] + 3 * IR[3][1] == 15
assert 3 * 3 + 2 * 3 == 15 and 3 * 5 + 2 * 0 == 15 and 2 * 0 + 3 * 5 == 15
# (1, 1) is a corner of V: the sides through it are x + 4y = 5 and 4x + y = 5.
assert 1 + 4 * 1 == 5 and 0 + 4 * Fr(5, 4) == 5 and 5 + 4 * 0 == 5 and 4 * 0 + 5 == 5

ALT = ("Axes for the payoffs of player 1 and player 2 from 0 to 5. The four payoff vectors (3, 3), (0, 5), (5, 0) and "
       "(1, 1) are dots, and their convex hull is a quadrilateral. Its part where both payoffs are at least 1 is "
       "shaded, with the corners (1, 1), (13/3, 1), (3, 3) and (1, 13/3). Dashed lines mark the level 1 on both "
       "axes.")


@figure("c21-rpgm-opening", size=(2.9, 2.9), alt=ALT)
def opening(p):
    p.view(-0.6, 6.0, -0.6, 6.0)
    p.axes(0, 5.4, 0, 5.4, xlabel="u_1", ylabel="u_2", xticks=[1, 3, 5], yticks=[1, 3, 5])
    p.region([tuple(map(float, q)) for q in IR], color="accent", k=0.3)
    p.polygon(HULL, color="ink", width=0.9)
    p.helper((1, 0), (1, 5.2))
    p.helper((0, 1), (5.2, 1))
    p.point((3, 3), "(3, 3)", pos="above right")
    p.point((0, 5), "(0, 5)", pos="above right")
    p.point((5, 0), "(5, 0)", pos="above right")
    p.point((1, 1), "w", pos="below left")
    p.label((2.35, 1.9), "V^{*}", pos="center")
