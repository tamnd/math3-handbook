"""G7, Chapter 11, fig:cubs-incidence. The table of the 27 lines: a cell is filled if the two lines meet.

The program computes the products of the classes eq:cubs-classes and checks that each row has ten filled cells.
"""

import itertools

import numpy as np

from mhb.figlib import figure

I = np.eye(6, dtype=int)
ONE = np.ones(6, dtype=int)
CLASSES = [(0, -I[i]) for i in range(6)] + [(2, ONE - I[i]) for i in range(6)] + \
    [(1, I[i] + I[j]) for i, j in itertools.combinations(range(6), 2)]
MEET = [[d * f - int(m @ n) == 1 for f, n in CLASSES] for d, m in CLASSES]
assert len(MEET) == 27 and all(sum(row) == 10 for row in MEET)
GROUPS = [("a_1, \\dots, a_6", 0, 6), ("b_1, \\dots, b_6", 6, 12), ("c_{12}, \\dots, c_{56}", 12, 27)]

ALT = ("A square table with 27 rows and 27 columns, divided into blocks for the lines a, b and c. The filled cells make a "
       "symmetric pattern. The blocks for a with a and for b with b are empty.")


@figure("g7-cubs-incidence", size=(3.6, 3.3), alt=ALT)
def incidence(cv):
    for i, row in enumerate(MEET):
        j = 0
        while j < 27:
            k = j
            while k < 27 and row[k]:
                k += 1
            if k > j:
                cv.polygon([(j, -i), (k, -i), (k, -i - 1), (j, -i - 1)], fill="accent", color=None)
            j = k + 1
    for n in range(28):
        w, c = (0.9, "ink") if n in (0, 6, 12, 27) else (0.25, "light")
        cv.segment((n, 0), (n, -27), color=c, width=w)
        cv.segment((0, -n), (27, -n), color=c, width=w)
    for n in (0, 6, 12, 27):
        cv.segment((n, 0), (n, -27), color="ink", width=0.9)
        cv.segment((0, -n), (27, -n), color="ink", width=0.9)
    for t, a, b in GROUPS:
        cv.label(((a + b) / 2, 0), t, pos="above")
        cv.label((0, -(a + b) / 2), t, pos="left")
