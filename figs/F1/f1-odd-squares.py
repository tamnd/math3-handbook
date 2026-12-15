"""F1, Chapter 7, fig:odd-squares. The odd numbers 1, 3, 5, 7, 9 as L-shapes that build a 5 by 5 square.

The k-th L-shape is the set of the squares of the k by k corner square that are not in the (k - 1) by (k - 1) one; it
has 2k - 1 squares. The method: the program builds each L-shape as a set of cells, checks its size 2k - 1 and that
the five shapes are disjoint with union the 5 by 5 square, so 1 + 3 + 5 + 7 + 9 = 25.
"""

from mhb.figlib import figure

N = 5
SHAPES = [{(i, j) for i in range(k) for j in range(k)} - {(i, j) for i in range(k - 1) for j in range(k - 1)}
          for k in range(1, N + 1)]
assert [len(s) for s in SHAPES] == [2 * k - 1 for k in range(1, N + 1)]
assert set().union(*SHAPES) == {(i, j) for i in range(N) for j in range(N)} and sum(map(len, SHAPES)) == N * N

ALT = ("A five by five square of small squares, cut into L-shapes that grow from the bottom left corner. The shapes "
       "have 1, 3, 5, 7 and 9 squares and are shaded and white in turn; the number of squares is written at the "
       "corner of each L.")


@figure("f1-odd-squares", size=(2.0, 2.0), alt=ALT)
def odd(c):
    s = 0.34
    for k, shape in enumerate(SHAPES, start=1):
        for (i, j) in shape:
            c.polygon([(i * s, j * s), ((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s), (i * s, (j + 1) * s)],
                      fill="accent!30" if k % 2 == 1 else None, color="ink", width=0.5)
        c.label(((k - 0.5) * s, (k - 0.5) * s), str(2 * k - 1), pos="center", size="footnotesize")
