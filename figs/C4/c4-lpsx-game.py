"""C4, Chapter 5, fig:lpsx-game. The lower envelope of a 2 x 3 matrix game and its highest point.

The payoff matrix is P = [[3, -1, 2], [-2, 2, 0]]: the row player picks a row, the column player picks a column, and
the column player pays P_ij to the row player. If the row player plays row 1 with probability q, the columns give the
expected payoffs 5q - 2, 2 - 3q and 2q. The row player can count on the lowest of the three lines. The program finds
the highest point of this lower envelope on a grid of q and by the two linear programs of a game, solved by the
tableau method of _c4lp after the shift by k = 3 that makes every payoff positive. Both give the value 1/2 at
q = 1/2, and the column player's optimal mixed strategy is (3/8, 5/8, 0): it never plays column 3, whose line lies
above the envelope at q = 1/2."""

from fractions import Fraction as Fr

from _c4lp import Tableau
from mhb.figlib import WIDE, figure

P = [[3, -1, 2], [-2, 2, 0]]
K = 3
LINES = [lambda s, j=j: s * P[0][j] + (1 - s) * P[1][j] for j in range(3)]
GRID = [Fr(i, 400) for i in range(401)]
BEST = max(GRID, key=lambda s: min(f(s) for f in LINES))
assert BEST == Fr(1, 2) and min(f(BEST) for f in LINES) == Fr(1, 2)

# The column player: maximize u1 + u2 + u3 subject to (P + K) u <= 1, u >= 0; then x = u / sum(u), v = 1/sum(u) - K.
Q = [[v + K for v in row] for row in P]
TC = Tableau([row + [1 if k == i else 0 for k in range(2)] for i, row in enumerate(Q)], [1, 1],
             [-1, -1, -1, 0, 0], [3, 4])
assert TC.solve("bland") == "optimal"
total = -TC.value()
X = [v / total for v in TC.point()[:3]]
assert 1 / total - K == Fr(1, 2) and X == [Fr(3, 8), Fr(5, 8), 0]
assert all(sum(P[i][j] * X[j] for j in range(3)) == Fr(1, 2) for i in range(2))
assert LINES[2](Fr(1, 2)) == 1 > Fr(1, 2)

ALT = ("Three lines over q from 0 to 1, the payoffs of the columns when the row player plays row 1 with probability "
       "q: 5q - 2, 2 - 3q and 2q. Their lower envelope is drawn thick in accent. It rises to its highest point at "
       "q = 1/2 with value 1/2, where the lines of columns 1 and 2 cross; the line of column 3 passes above that "
       "point.")


@figure("c4-lpsx-game", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def game(c):
    c.axes(0, 1, -2.2, 3.2, xlabel="q", ylabel="", xticks=[0.5, 1], yticks=[-2, -1, 1, 2, 3],
           xticklabels=[r"\tfrac12", "1"], over=0.06)
    names = [r"5q - 2", r"2 - 3q", r"2q"]
    for j, f in enumerate(LINES):
        c.segment((0, float(f(0))), (1, float(f(1))), color="muted", width=0.6)
    c.label((1, 3), names[0], pos="right", size="footnotesize")
    c.label((1, -1), names[1], pos="right", size="footnotesize")
    c.label((1, 2), names[2], pos="right", size="footnotesize")
    env = [(float(s), float(min(f(s) for f in LINES))) for s in GRID[::8]]
    c.polyline(env, color="accent", width=1.4)
    c.helper((0.5, 0), (0.5, 0.5))
    c.point((0.5, 0.5), color="accent")
    c.label((0.63, 0.5), r"\text{value } \tfrac12", pos="right", color="accent")
