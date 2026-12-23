"""T5, Chapter 10, fig:lpos-reciprocity. The quadratic symbols of the monic irreducible polynomials of degree at most 2
over F_3, by a search for squares.
"""

import itertools

from mhb.figlib import FULL, figure

PLACES = [((0, 1), "t"), ((1, 1), "t+1"), ((2, 1), "t+2"), ((1, 0, 1), "t^2+1"), ((2, 1, 1), "t^2+t+2"),
          ((2, 2, 1), "t^2+2t+2")]


def mod(a, b):
    a = [x % 3 for x in a]
    while len(a) >= len(b):
        top, s = a[-1], len(a) - len(b)
        for i, x in enumerate(b):
            a[i + s] = (a[i + s] - top * x) % 3
        a.pop()
    return tuple(a + [0] * (len(b) - 1 - len(a)))


def symbol(p, q):
    r = mod(p, q)
    if not any(r):
        return 0
    n = len(q) - 1
    for a in itertools.product(range(3), repeat=n):
        square = [0] * (2 * n - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(a):
                square[i + j] += x * y
        if mod(square, q) == r:
            return 1
    return -1


TABLE = [[symbol(p, q) for q, _ in PLACES] for p, _ in PLACES]
assert TABLE == [[0, 1, -1, 1, -1, -1], [-1, 0, 1, -1, -1, 1], [1, -1, 0, -1, 1, -1],
                 [1, -1, -1, 0, -1, -1], [-1, -1, 1, -1, 0, -1], [-1, 1, -1, -1, -1, 0]]
for i, j in itertools.combinations(range(6), 2):
    assert TABLE[i][j] == TABLE[j][i] * (-1 if i < 3 and j < 3 else 1)

ALT = ("A table with six rows and six columns for t, t+1, t+2, t^2+1, t^2+t+2 and t^2+2t+2. The diagonal has zeros. The "
       "rows are 0 1 -1 1 -1 -1, then -1 0 1 -1 -1 1, then 1 -1 0 -1 1 -1, then 1 -1 -1 0 -1 -1, then -1 -1 1 -1 0 -1, "
       "then -1 1 -1 -1 -1 0. Cells with the value 1 are filled.")


@figure("t5-lpos-reciprocity", size=(FULL, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.6, 6.05, -0.05, 6.9)
    for i, row in enumerate(TABLE):
        y = 5 - i
        for j, s in enumerate(row):
            if s == 1:
                c.region([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], color="accent")
            c.label((j + 0.5, y + 0.5), str(s), pos="center", size="footnotesize", color="muted" if s == 0 else "ink",
                    gap=0)
        c.label((-0.12, y + 0.5), PLACES[i][1], pos="left", size="scriptsize", gap=0)
        c.label((i + 0.5, 6.3), PLACES[i][1], pos="center", size="scriptsize", gap=0)
    for k in range(7):
        w = 1.1 if k in (0, 3, 6) else 0.4
        c.segment((k, 0), (k, 6), color="ink", width=w)
        c.segment((0, k), (6, k), color="ink", width=w)
    c.segment((-1.55, 6.75), (0, 6), color="muted", width=0.5)
    c.label((-1.2, 6.2), "P", pos="center", size="footnotesize", gap=0)
    c.label((-0.35, 6.6), "Q", pos="center", size="footnotesize", gap=0)
