"""N15, Chapter 2, fig:hart-induction. The steps of the Dolbeault-Grothendieck lemma for n = 3 and type (0, 1).

After j steps the last j differentials are gone and the coefficients are holomorphic in the last j variables. The
program checks that the open sets shrink and always contain the closed polydisc.
"""

from mhb.figlib import FULL, figure

DISC = 0.30
SIZE = (0.62, 0.54, 0.46, 0.38)
assert all(a > b > DISC for a, b in zip(SIZE, SIZE[1:]))
WORDS = ("no condition", r"$z_3$", r"$z_2$, $z_3$", r"$z_1$, $z_2$, $z_3$")
NAMES = (r"f", r"f - \bar\partial u_3", r"f - \bar\partial (u_3 + u_2)", r"f - \bar\partial (u_3 + u_2 + u_1)")
FILLED = [[j < 3 - row for j in range(3)] for row in range(4)]
assert [sum(r) for r in FILLED] == [3, 2, 1, 0]

ALT = ("A table with four rows. The first row is f and has three filled boxes, one for each of the three differentials. "
       "In each next row the last filled box becomes empty, so the last row has three empty boxes. On the left a square "
       "for the open set becomes smaller from row to row, but a small dark square, the closed polydisc, stays in it. On "
       "the right stand the variables in which the coefficients are holomorphic: none, the third, the last two, all.")


@figure("n15-hart-induction", size=(FULL, 3.0), alt=ALT)
def induction(c):
    H, X = 1.5, (3.95, 5.05, 6.15)
    c.view(-0.8, 9.5, -3 * H - 0.8, 1.35)
    for x, j in zip(X, (1, 2, 3)):
        c.label((x, 0.98), rf"d\bar z_{j}", pos="center", size="footnotesize")
    c.text((8.1, 0.98), "holomorphic in", pos="center", size="footnotesize")
    for row in range(4):
        y, s = -H * row, SIZE[row]
        c.rounded_rect(-s, y - s, s, y + s, 0.06, color="accent", width=0.8, fill="accent!16")
        c.rounded_rect(-DISC, y - DISC, DISC, y + DISC, 0.04, color="ink", width=0.7, fill="ink!45")
        c.label((2.05, y), NAMES[row], pos="center", size="footnotesize")
        for x, full in zip(X, FILLED[row]):
            c.rounded_rect(x - 0.36, y - 0.36, x + 0.36, y + 0.36, 0.05, color="accent" if full else "muted",
                           width=0.8, fill="accent!45" if full else None, dash="solid" if full else "dashed")
        c.text((8.1, y), WORDS[row], pos="center", size="footnotesize")
        if row < 3:
            c.arrow((X[2 - row], y - 0.45), (X[2 - row], y - H + 0.45), color="ink", width=0.8)
