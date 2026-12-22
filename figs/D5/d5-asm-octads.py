"""D5, Chapter 11, fig:asm-octads. Ten octads of the extended Golay code on a grid of 4 rows and 6 columns.

The columns are the six sets of ex:asm-octads for F = {1, 2, 3, 4}. The order of the columns and of the cells in a column
was found by a search, so that many octads look regular. The program lists the 759 octads with the generator matrix
[I | B] of Chapter 3. It checks that each two columns form an octad, that each drawn set is an octad, and how it meets the
columns. It also checks that the 759 octads have these three patterns only.
"""

from collections import Counter
from itertools import combinations

from mhb.figlib import FULL, figure

SQUARES = {x * x % 11 for x in range(11)}
ROWS = [(1 << i) | sum(1 << (12 + j) for j in range(12) if (i == 0) != (j == 0) or (i > 0 and j > 0 and (j - i) % 11 in SQUARES))
        for i in range(12)]
WORDS = [0]
for row in ROWS:
    WORDS += [w ^ row for w in WORDS]
OCTADS = {frozenset(j + 1 for j in range(24) if w >> j & 1) for w in WORDS if w.bit_count() == 8}
COLUMNS = [[2, 1, 3, 4], [20, 12, 24, 15], [9, 6, 19, 7], [11, 13, 22, 8], [14, 21, 16, 5], [17, 18, 23, 10]]
assert len(OCTADS) == 759 and all(frozenset(a + b) in OCTADS for a, b in combinations(COLUMNS, 2))


def pattern(octad):
    return tuple(sorted((len(octad & set(col)) for col in COLUMNS), reverse=True))


FOUR, TWO, THREE = (4, 4, 0, 0, 0, 0), (2, 2, 2, 2, 0, 0), (3, 1, 1, 1, 1, 1)
assert Counter(map(pattern, OCTADS)) == {FOUR: 15, TWO: 360, THREE: 384}


def cells(*rows):
    """The octad with these rows in the columns 1 to 6. Each entry is a string of row numbers."""
    o = frozenset(COLUMNS[j][int(i)] for j, part in enumerate(rows) for i in part)
    assert o in OCTADS
    return o


def through(*points):
    """The octad through five points."""
    found = [o for o in OCTADS if o >= set(points)]
    assert len(set(points)) == 5 and len(found) == 1
    return found[0]


DRAWN = [cells("0123", "0123", "", "", "", ""), cells("", "", "0123", "0123", "", ""), cells("0123", "", "", "", "0123", ""),
         cells("01", "01", "01", "01", "", ""), cells("03", "03", "", "", "03", "03"),
         cells("", "", "12", "12", "12", "12"), through(1, 2, 20, 24, 9),
         cells("123", "0", "0", "0", "0", "0"), cells("0", "0", "0", "123", "0", "0"), through(1, 12, 9, 22, 5)]
assert len(set(DRAWN)) == 10 and [pattern(o) for o in DRAWN] == [FOUR] * 3 + [TWO] * 4 + [THREE] * 3

ALT = ("Left: a grid of 4 rows and 6 columns with the numbers of the positions. The first column has 2, 1, 3, 4, the second 20, "
       "12, 24, 15, the third 9, 6, 19, 7, the fourth 11, 13, 22, 8, the fifth 14, 21, 16, 5, the sixth 17, 18, 23, 10. "
       "Right: ten small grids with 8 filled cells each. In three grids two columns are full. In four grids four columns "
       "have two filled cells. In three grids one column has three filled cells and each other column has one.")


def box(x, y, s):
    return [(x, y), (x + s, y), (x + s, y - s), (x, y - s)]


@figure("d5-asm-octads", size=(FULL, 1.7), aspect="equal", alt=ALT)
def octads(c):
    s = 1.75
    for j, col in enumerate(COLUMNS):
        for i, x in enumerate(col):
            c.polygon(box(j * s, -1 - i * s, s), color="muted", width=0.5, fill="white")
            c.label(((j + 0.5) * s, -1 - (i + 0.5) * s), str(x), pos="center", size="scriptsize", gap=0)
    for n, o in enumerate(DRAWN):
        x0, y0 = 12.4 + 7 * (n % 5), -5 * (n // 5)
        for j, col in enumerate(COLUMNS):
            for i, x in enumerate(col):
                c.polygon(box(x0 + j, y0 - i, 1), color="muted", width=0.4, fill="accent" if x in o else "white")
