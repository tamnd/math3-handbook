"""A1, Chapter 2, fig:elimination-steps. The three planes after each step of elimination.

The system x + y + z = 6, 2x + y - z = 1, x - y + 2z = 5. (a) The system. (b) After R2 -> R2 - 2R1 and
R3 -> R3 - R1 the second and third planes contain the direction of the x axis. (c) After R3 -> R3 - 2R2 the third
plane is z = 3. The steps are computed here in exact arithmetic; the program checks that each stage has the one
solution (1, 2, 3), which planes_meet draws in the accent. Each plane keeps its tint and its outline in the three
panels: the first in the accent, the second in grey, the third in ink.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib.linalg import planes_meet

START = [(1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)]
CENTER, HALF = (1, 2, 3), 1.5


def stages():
    """The augmented matrix after each column is cleared below its pivot."""
    m = [[Fraction(x) for x in r] for r in START]
    out = [[tuple(r) for r in m]]
    for col in range(2):
        for i in range(col + 1, 3):
            c = m[i][col] / m[col][col]
            m[i] = [a - c * b for a, b in zip(m[i], m[col], strict=True)]
        out.append([tuple(r) for r in m])
    return out


STAGES = stages()
assert STAGES[1] == [(1, 1, 1, 6), (0, -1, -3, -11), (0, -2, 1, -1)]
assert STAGES[2] == [(1, 1, 1, 6), (0, -1, -3, -11), (0, 0, 7, 21)]
EDGES = ("accent", "muted", "ink")              # each plane keeps its tint and its outline in the three panels
WORDS = ["the system", "column 1 cleared", "echelon form"]
# One camera for the three panels, on the side of -x and -y and a little high: the x axis runs across the page, so a
# plane that contains its direction has level top and bottom edges, and the plane z = 3 of (c) is seen flat.
VIEW = (-110, 34)


ALT = ("Three boxes with small axes, each with three planes through one dot, one tinted and two grey. (a) The "
       "planes at different slants. (b) column 1 cleared: the grey planes run along the x direction, one nearly "
       "upright, one nearly flat. (c) echelon form: the upright one has turned level.")


@figure("a1-elimination-steps", size=(FULL, 2.2), panels=3, view=VIEW, alt=ALT)
def elimination_steps(*panels):
    lo = [a - HALF for a in CENTER]
    for c, rows, words in zip(panels, STAGES, WORDS, strict=True):
        assert planes_meet(c, [[float(x) for x in r] for r in rows], half=HALF, center=CENTER, edges=EDGES) == "one"
        c.axes3(0.9, origin=lo)
        c.caption = words
