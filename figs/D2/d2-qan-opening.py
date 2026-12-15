"""D2, Chapter 4, fig:qan-opening. The six lattice paths in a 2 x 2 box, sorted by the area above them.

A word of two ones and two zeros is a path from (0, 0) to (2, 2): a one is a step E and a zero a step N. The cells
of the box above the path are coloured. The method: the program lists the six words, draws each path, and checks that
the number of coloured cells equals the number of inversions of the word, so that the areas are 0, 1, 2, 2, 3, 4.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

N, K = 4, 2
WORDS = []
for ones in combinations(range(N), K):
    WORDS.append([1 if i in ones else 0 for i in range(N)])


def inv(u):
    return sum(u[i] > u[j] for i in range(len(u)) for j in range(i + 1, len(u)))


def path(u):
    pts = [(0, 0)]
    for a in u:
        x, y = pts[-1]
        pts.append((x + 1, y) if a else (x, y + 1))
    return pts


def above(u):
    """The cells (x, y) of the box above the path: the step E in column x is below height y."""
    cells = []
    x = h = 0
    for a in u:
        if a:
            cells += [(x, y) for y in range(h, N - K)]
            x += 1
        else:
            h += 1
    return cells


WORDS.sort(key=inv)
for u in WORDS:
    assert len(above(u)) == inv(u)
assert [inv(u) for u in WORDS] == [0, 1, 2, 2, 3, 4]

ALT = ("Six 2 by 2 grids in a row. In each a path of four unit steps goes from the bottom left corner to the top right "
       "corner, and the cells above the path are shaded. The words under the grids are 0011, 0101, 0110, 1001, 1010 "
       "and 1100, with 0, 1, 2, 2, 3 and 4 shaded cells.")


@figure("d2-qan-opening", size=(FULL, 1.25), alt=ALT)
def opening(c):
    for i, u in enumerate(WORDS):
        ox = i * 3.2
        for (x, y) in above(u):
            c.polygon([(ox + x, y), (ox + x + 1, y), (ox + x + 1, y + 1), (ox + x, y + 1)],
                      fill=tint("accent", 0.45), color="light", width=style.CTRL)
        for t in range(K + 1):
            c.segment((ox + t, 0), (ox + t, N - K), color="light", width=style.CTRL)
        for t in range(N - K + 1):
            c.segment((ox, t), (ox + K, t), color="light", width=style.CTRL)
        c.polyline([(ox + x, y) for (x, y) in path(u)], color="ink", width=style.VECTOR)
        c.text((ox + 1, -0.45), "".join(map(str, u)), pos="center", size="footnotesize")
        c.label((ox + 1, -1.05), rf"\text{{area}} = {inv(u)}", pos="center", size="footnotesize", color="muted")
