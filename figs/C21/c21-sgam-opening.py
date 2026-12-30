"""C21, Chapter 1, fig:sgam-opening. The prisoner's dilemma, the battle of the sexes and matching pennies.

Each panel is the 2 x 2 table of one game. In each cell the payoff of the row player is on the left and the payoff of
the column player on the right. A payoff is in the accent when it is a best response: the row player's payoff is the
largest in its column, and the column player's payoff is the largest in its row. A cell is shaded when both payoffs
are best responses, that is, when the cell is a pure equilibrium. The program finds the best responses and the pure
equilibria from the tables and checks them against the text: (D, D) in the prisoner's dilemma, (O, O) and (F, F) in
the battle of the sexes, and none in matching pennies.
"""

from mhb.figlib import FULL, figure

GAMES = [
    ("prisoner's dilemma", ("C", "D"), [[(3, 3), (0, 5)], [(5, 0), (1, 1)]]),
    ("battle of the sexes", ("O", "F"), [[(2, 1), (0, 0)], [(0, 0), (1, 2)]]),
    ("matching pennies", ("H", "T"), [[(1, -1), (-1, 1)], [(-1, 1), (1, -1)]]),
]


def best(table):
    """For each cell, whether the row payoff and the column payoff are best responses."""
    out = {}
    for i in range(2):
        for j in range(2):
            r = table[i][j][0] >= max(table[k][j][0] for k in range(2))
            c = table[i][j][1] >= max(table[i][k][1] for k in range(2))
            out[i, j] = (r, c)
    return out


EQ = [sorted(k for k, v in best(t).items() if all(v)) for _, _, t in GAMES]
assert EQ == [[(1, 1)], [(0, 0), (1, 1)], []]

ALT = ("Three panels, each a table of two rows and two columns with the payoffs of one game: the prisoner's dilemma, "
       "the battle of the sexes and matching pennies. Payoffs that are best responses are in the accent color. In "
       "the prisoner's dilemma the cell of both D is shaded, in the battle of the sexes the two cells of the diagonal "
       "are shaded, and in matching pennies no cell is shaded.")


@figure("c21-sgam-opening", size=(FULL, 1.45), panels=3, alt=ALT)
def opening(*panels):
    for p, (name, names, table) in zip(panels, GAMES):
        p.view(-0.75, 4.1, -0.15, 2.55)
        marks = best(table)
        for i in range(2):
            for j in range(2):
                x0, y0 = 2 * j, 1 - i
                if all(marks[i, j]):
                    p.region([(x0, y0), (x0 + 2, y0), (x0 + 2, y0 + 1), (x0, y0 + 1)], color="accent")
                xc, yc = x0 + 1, y0 + 0.5
                a, b = table[i][j]
                ra, rb = marks[i, j]
                p.label((xc - 0.06, yc), f"{a},", pos="left", color="accent" if ra else "ink", gap=0)
                p.label((xc + 0.06, yc), f"{b}", pos="right", color="accent" if rb else "ink", gap=0)
        for t in (0, 1, 2):
            p.segment((0, t), (4, t), color="muted", width=0.5)
        for t in (0, 2, 4):
            p.segment((t, 0), (t, 2), color="muted", width=0.5)
        for k in range(2):
            p.label((2 * k + 1, 2), names[k], pos="above", gap=3)
            p.label((0, 1.5 - k), names[k], pos="left", gap=4)
        p.caption = name
