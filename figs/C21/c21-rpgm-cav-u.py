"""C21, Chapter 7, fig:rpgm-cav-u. The value u of the average game and its concavification, for the game that
reveals in part.

G^1 has the rows (4, 0, 2) and (4, 0, -2), and G^2 has the rows (0, 4, -2) and (0, 4, 2). The average game
D(p) = p G^1 + (1 - p) G^2 has the value u(p) = min(4p, 4 - 4p, |4p - 2|), and cav u(p) = min(4p, 1, 4 - 4p). The
program computes the value of D(p) exactly on the grid p = k/48 (a 2 x 3 matrix game: the row player mixes with
weight s on the top row, and the value is the maximum over s of the least column payoff, which is reached at a
vertex of the upper envelope), compares it with the formula for u, and checks that the formula for cav u is the
least concave function above u on that grid.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

G1 = [[4, 0, 2], [4, 0, -2]]
G2 = [[0, 4, -2], [0, 4, 2]]


def value(p):
    M = [[p * G1[r][c] + (1 - p) * G2[r][c] for c in range(3)] for r in range(2)]
    cand = {Fr(0), Fr(1)}
    for c in range(3):
        for d in range(c + 1, 3):
            a = (M[0][c] - M[1][c]) - (M[0][d] - M[1][d])
            if a != 0:
                s = (M[1][d] - M[1][c]) / a
                if 0 <= s <= 1:
                    cand.add(s)
    return max(min(s * M[0][c] + (1 - s) * M[1][c] for c in range(3)) for s in cand)


def u(p):
    return min(4 * p, 4 - 4 * p, abs(4 * p - 2))


def cav(p):
    return min(4 * p, Fr(1), 4 - 4 * p)


GRID = [Fr(k, 48) for k in range(49)]
for p in GRID:
    assert value(p) == u(p)
    assert cav(p) >= u(p)
# cav is concave: on the grid its second differences are <= 0.
assert all(cav(GRID[k - 1]) + cav(GRID[k + 1]) <= 2 * cav(GRID[k]) for k in range(1, 48))
# cav is the least concave majorant: each value is a chord of two points of the graph of u.
for p in GRID:
    best = max(((q - p) * u(r) + (p - r) * u(q)) / (q - r) if q != r else u(p)
               for r in GRID if r <= p for q in GRID if q >= p)
    assert best == cav(p)
assert u(Fr(1, 2)) == 0 and cav(Fr(1, 2)) == 1 and u(Fr(1, 4)) == u(Fr(3, 4)) == 1

ALT = ("Axes with p from 0 to 1 and values from 0 to 1. The graph of u is a zigzag of four straight pieces: it rises "
       "from 0 at p = 0 to 1 at p = 1/4, falls to 0 at p = 1/2, rises to 1 at p = 3/4 and falls to 0 at p = 1. The "
       "dashed graph of cav u rises from 0 to 1 on [0, 1/4], is constant 1 on [1/4, 3/4], and falls to 0 on "
       "[3/4, 1]. Dots mark u = 0 and cav u = 1 at p = 1/2.")


@figure("c21-rpgm-cav-u", size=(3.2, 2.1), aspect="auto", alt=ALT)
def cavu(p):
    p.view(-0.12, 1.2, -0.2, 1.32)
    p.axes(0, 1.0, 0, 1.08, xlabel="p", ylabel="", xticks=[0.25, 0.5, 0.75, 1],
           xticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"], yticks=[1], over=0.08)
    p.path([(0, 0), (0.25, 1), (0.75, 1), (1, 0)], color="ink", width=1.0, dash="dashed")
    p.curve([(float(q), float(u(q))) for q in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1))])
    p.point((0.5, 0), None)
    p.point((0.5, 1), None)
    p.label((0.5, 0.42), "u", pos="center", color="accent")
    p.label((0.5, 1.0), r"\operatorname{cav} u", pos="above", gap=3)
