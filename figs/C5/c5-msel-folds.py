"""C5, Chapter 6, fig:msel-folds. The ten folds of 10-fold cross-validation of the 50 training cars of Section 6.1:
one row per round, one column per car in the order of the file, and the car is dark in the round where it is held
out. The folds come from one uniform number per car (seed 6): the car of rank r, counted from 0, goes to fold
(r mod 10) + 1. The program checks that each fold has 5 cars, that each car is held out once, and the cars of fold 1
that the text names: the 2nd, 6th, 17th, 30th and 48th training cars."""

import numpy as np

from _msel import FOLD_SEED, K_FOLDS, N_TRAIN, folds
from mhb.figlib import WIDE, figure

F = folds(N_TRAIN, K_FOLDS, FOLD_SEED)
assert np.all(np.bincount(F, minlength=K_FOLDS) == 5)
FIRST = [int(i) + 1 for i in np.flatnonzero(F == 0)]
assert FIRST == [2, 6, 17, 30, 48], FIRST

ALT = ("A grid of 10 rows and 50 columns of small squares. Each row is one round of 10-fold cross-validation and "
       "each column is one of the 50 training cars in the order of the file. In each row 5 squares are dark: the cars "
       "held out in that round, scattered along the row. Each column has exactly one dark square.")


@figure("c5-msel-folds", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def fold_grid(c):
    for i in range(N_TRAIN):
        for j in range(K_FOLDS):
            x0, y0 = i + 0.08, K_FOLDS - 1 - j + 0.08
            box = [(x0, y0), (x0 + 0.84, y0), (x0 + 0.84, y0 + 0.84), (x0, y0 + 0.84)]
            if F[i] == j:
                c.region(box, color="series1", k=0.0)
            else:
                c.region(box, color="muted", k=0.8)
    for j in range(K_FOLDS):
        c.text((-0.3, K_FOLDS - 1 - j + 0.5), f"{j + 1}", pos="left", size="footnotesize")
    c.text((-2.2, K_FOLDS / 2), "fold", pos="left", size="footnotesize")
    for i in (1, 10, 20, 30, 40, 50):
        c.text((i - 0.5, -0.2), f"{i}", pos="below", size="footnotesize")
    c.text((25, -1.6), "training car", pos="below", size="footnotesize")
