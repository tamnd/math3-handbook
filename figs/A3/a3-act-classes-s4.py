"""A3, Chapter 4, fig:act-classes-s4. The elements of S4 grouped by conjugacy class.

The program computes the conjugacy classes of S4 by conjugating each element by all 24 elements, and checks that the
classes are the five cycle types: the identity (1), the transpositions (6), the products of two disjoint
transpositions (3), the 3-cycles (8) and the 4-cycles (6). 1 + 6 + 3 + 8 + 6 = 24.
"""

import itertools

from mhb.figlib import FULL, figure, tint

ELEMS = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def cycles(p):
    seen, cs = set(), []
    for i in range(4):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        cs.append(c)
    return cs


def name(p):
    s = "".join("(" + r"\,".join(str(x + 1) for x in c) + ")" for c in cycles(p) if len(c) > 1)
    return s or "e"


CLASSES = []
done = set()
for x in ELEMS:
    if x in done:
        continue
    cl = sorted({mul(g, mul(x, inv(g))) for g in ELEMS})
    done.update(cl)
    CLASSES.append(cl)
TYPES = [sorted(len(c) for c in cycles(cl[0])) for cl in CLASSES]
for cl, t in zip(CLASSES, TYPES):
    assert all(sorted(len(c) for c in cycles(p)) == t for p in cl)
ORDER = [[1, 1, 1, 1], [1, 1, 2], [2, 2], [1, 3], [4]]
CLASSES = [next(cl for cl, t in zip(CLASSES, TYPES) if t == o) for o in ORDER]
assert [len(c) for c in CLASSES] == [1, 6, 3, 8, 6]
TITLES = ["e", r"(a\,b)", r"(a\,b)(c\,d)", r"(a\,b\,c)", r"(a\,b\,c\,d)"]
COLS = ["ink", "series1", "series2", "series3", "series4"]
ROWS = [1, 3, 3, 4, 3]
WIDTHS = [0.8, 1.6, 1.25, 1.8, 2.2]

ALT = ("Five boxes side by side holding the 24 elements of S4 in cycle notation: the identity alone; the six "
       "transpositions; the three products of two disjoint transpositions; the eight 3-cycles; the six 4-cycles. "
       "Each box has its size written above it, 1, 6, 3, 8 and 6, and the shape of its cycles below it.")


@figure("a3-act-classes-s4", size=(FULL, 1.9), alt=ALT)
def classes(c):
    x = 0.0
    for k, cl in enumerate(CLASSES):
        w, rows = WIDTHS[k], ROWS[k]
        cols = (len(cl) + rows - 1) // rows
        c.rounded_rect(x, 0, x + w, 3.0, 0.12, color=COLS[k], width=0.8, fill=tint(COLS[k], 0.9))
        for i, p in enumerate(sorted(cl, key=name)):
            col, row = divmod(i, rows)
            cx = x + w * (col + 0.5) / cols
            c.label((cx, 2.55 - 0.65 * row), name(p), pos="center", size="scriptsize")
        c.text((x + w / 2, 3.05), f"{len(cl)}", pos="above", size="footnotesize", color=COLS[k])
        c.label((x + w / 2, -0.05), TITLES[k], pos="below", size="scriptsize")
        x += w + 0.15
