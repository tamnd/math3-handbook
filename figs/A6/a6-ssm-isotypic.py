"""A6, Chapter 10, fig:ssm-isotypic. The matrix of an endomorphism of M = S_1^2 + S_2.

The rows and columns are indexed by the summands S_1, S_1, S_2. An entry (a, c) lies in Hom(S_c, S_a), which is 0
when S_a and S_c are not isomorphic. The program builds the pattern from the types and checks that the nonzero
entries form a 2 x 2 block and a 1 x 1 block.
"""

from mhb.figlib import FULL, figure

TYPES = [1, 1, 2]
ENTRY = [[rf"D_{TYPES[a]}" if TYPES[a] == TYPES[b] else "0" for b in range(3)] for a in range(3)]
assert sum(e != "0" for row in ENTRY for e in row) == 2 * 2 + 1 * 1

ALT = ("A 3 by 3 grid. The rows and the columns are labelled S 1, S 1, S 2. The upper left 2 by 2 block is shaded in "
       "the accent colour, with the entry D 1 in each cell. The lower right cell is shaded and holds D 2. The other "
       "four cells hold 0.")

C = 0.7


def cell(a, b):
    return (b * C + C / 2, -a * C - C / 2)


@figure("a6-ssm-isotypic", size=(FULL, 1.9), alt=ALT)
def isotypic(c):
    for x0, y0, n in ((0, 0, 2), (2, 2, 1)):
        c.region([(x0 * C, -y0 * C), ((x0 + n) * C, -y0 * C), ((x0 + n) * C, -(y0 + n) * C),
                  (x0 * C, -(y0 + n) * C)], color="accent", k=0.82, edge="accent")
    for i in range(4):
        c.path([(i * C, 0), (i * C, -3 * C)], color="muted", width=0.4)
        c.path([(0, -i * C), (3 * C, -i * C)], color="muted", width=0.4)
    for a in range(3):
        for b in range(3):
            e = ENTRY[a][b]
            c.label(cell(a, b), e, pos="center", size="footnotesize", color="muted" if e == "0" else "ink")
        name = rf"S_{TYPES[a]}"
        c.label((-0.05, cell(a, 0)[1]), name, pos="left", size="footnotesize")
        c.label((cell(0, a)[0], 0.05), name, pos="above", size="footnotesize")
    c.label((3 * C + 0.4, -1.5 * C), r"\operatorname{End}(M) \cong M_2(D_1) \times D_2", pos="right",
            size="footnotesize")
