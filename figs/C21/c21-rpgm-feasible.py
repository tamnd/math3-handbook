"""C21, Chapter 7, fig:rpgm-feasible. The feasible and the individually rational payoffs of the battle of the sexes.

The stage game pays (2, 1) and (1, 2) on the two coordinated profiles and (0, 0) on the other two. The feasible set is
the triangle with the corners (0, 0), (2, 1) and (1, 2). The minmax payoffs are w_1 = w_2 = 2/3, and the mixed
equilibrium pays (2/3, 2/3). The individually rational part, where both payoffs are at least 2/3, is the pentagon with
the corners (2/3, 2/3), (4/3, 2/3), (2, 1), (1, 2) and (2/3, 4/3). The program checks these corners and the minmax
value: if player 2 plays the first column with probability q, player 1 gets max(2q, 1 - q), which is least, 2/3, at
q = 1/3.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

W = Fr(2, 3)
assert min(max(2 * q, 1 - q) for q in (Fr(k, 300) for k in range(301))) == W
assert max(2 * Fr(1, 3), 1 - Fr(1, 3)) == W
PENT = [(W, W), (2 * W, W), (2, 1), (1, 2), (W, 2 * W)]
# (4/3, 2/3) lies on the side y = x/2 from (0, 0) to (2, 1), and (2/3, 4/3) on the side y = 2x.
assert PENT[1][1] == PENT[1][0] / 2 and PENT[4][1] == 2 * PENT[4][0]
# (2/3, 2/3) is inside the triangle: x/2 < y < 2x.
assert W / 2 < W < 2 * W

ALT = ("Axes for the payoffs of the two players from 0 to 2. The feasible payoffs form the triangle with the corners "
       "(0, 0), (2, 1) and (1, 2). Dashed lines at the level 2/3 on both axes cut off a shaded pentagon with the "
       "corners (2/3, 2/3), (4/3, 2/3), (2, 1), (1, 2) and (2/3, 4/3). A dot at (2/3, 2/3) marks the mixed "
       "equilibrium.")


@figure("c21-rpgm-feasible", size=(2.7, 2.7), alt=ALT)
def feasible(p):
    p.view(-0.35, 2.55, -0.35, 2.55)
    p.axes(0, 2.2, 0, 2.2, xlabel="u_1", ylabel="u_2", xticks=[float(W), 1, 2], yticks=[float(W), 1, 2],
           xticklabels=[r"\tfrac23", "1", "2"], yticklabels=[r"\tfrac23", "1", "2"])
    p.region([(float(x), float(y)) for x, y in PENT], color="accent", k=0.3)
    p.polygon([(0, 0), (2, 1), (1, 2)], color="ink", width=0.9)
    p.helper((float(W), 0), (float(W), 2.1))
    p.helper((0, float(W)), (2.1, float(W)))
    p.point((2, 1), "(2, 1)", pos="right")
    p.point((1, 2), "(1, 2)", pos="above right")
    p.point((float(W), float(W)), None)
