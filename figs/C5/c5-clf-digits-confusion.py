"""C5, Chapter 5, fig:clf-digits-confusion. The confusion matrix of the multinomial logistic model on the digits: the
1797 digits of 8 by 8 pixels, divided by 16 and split by seed 20260505 into 1200 training and 597 test digits. Newton's
method with the penalty lambda = 0.1 stops after 8 steps at the penalized l = -85.07, from -1200 log 10 = -2763.10. A row is the
true digit and a column the predicted digit; the diagonal holds the 574 right calls, and the 23 errors are printed off
it, the largest four fives called nine and three eights called one. The program checks these numbers."""

import math

import numpy as np

from _clf import confusion, design, digits, softmax_fit
from mhb.figlib import WIDE, figure, tint

Xtr, ytr, Xte, yte = digits()
assert len(ytr) == 1200 and len(yte) == 597
B, LS = softmax_fit(Xtr, ytr, 10, 0.1)
assert len(LS) == 9 and round(LS[0], 2) == round(-1200 * math.log(10), 2) == -2763.10 and round(LS[-1], 2) == -85.07
PRED = np.argmax(design(Xte) @ B.T, 1)
C = confusion(PRED, yte, 10)
OFF = C - np.diag(np.diag(C))
assert np.trace(C) == 574 and OFF.sum() == 23 and C[5, 9] == 4 and C[8, 1] == 3
assert OFF.max() == 4 and (OFF == 4).sum() == 1 and (OFF == 3).sum() == 1
assert int((np.argmax(design(Xtr) @ B.T, 1) != ytr).sum()) == 3

ALT = ("A ten by ten table with the true digits 0 to 9 down the left and the predicted digits 0 to 9 across the top. "
       "The diagonal cells are dark and hold the counts of right calls, from 47 to 64. Most other cells are empty. "
       "The off-diagonal cells with errors are shaded and hold small counts; the largest are 4 in row 5, column 9 "
       "and 3 in row 8, column 1.")


@figure("c5-clf-digits-confusion", size=(WIDE, 2.9), aspect="equal", alt=ALT)
def confusion_plot(c):
    for a in range(10):
        c.text((-0.9, -a), str(a), size="footnotesize")
        c.text((a, 0.9), str(a), size="footnotesize")
        for b in range(10):
            n = C[a, b]
            if a == b:
                fill, ink = tint("series1", 0.15), "white"
            elif n > 0:
                fill, ink = tint("series2", 0.85 - 0.12 * n), "ink"
            else:
                fill, ink = tint("muted", 0.92), None
            c.path([(b - 0.5, -a - 0.5), (b + 0.5, -a - 0.5), (b + 0.5, -a + 0.5), (b - 0.5, -a + 0.5)],
                   color="white", width=0.6, closed=True, fill=fill, layer=1)
            if ink:
                c.text((b, -a), str(n), size="footnotesize", color=ink)
    c.text((4.5, 1.6), "predicted digit", size="footnotesize")
    c.text((-1.6, -4.5), "true digit", pos="left", size="footnotesize")
    c.view(-3.6, 9.6, -9.6, 2.0)
