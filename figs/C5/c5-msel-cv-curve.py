"""C5, Chapter 6, fig:msel-cv-curve. 10-fold cross-validation of the lasso of the 1199 training wines of Chapter 4
over its grid of 100 weights from lam_max to lam_max / 1000, with folds from seed 6 and each fold standardized on
its own training rows. The curve is the cross-validated error; the bars are one standard error above and below at
every fourth weight; the dotted lines mark lam_min and the weight of the one standard error rule. The program checks
the numbers that the text quotes: lam_min = 0.00422 with the error 0.422 and the standard error 0.013 and 10 nonzero
coefficients; the one standard error rule picks lam = 0.0453, with 7 nonzero coefficients; on the test wines they
give 0.435 and 0.434."""

import numpy as np

from _msel import lasso_cv
from _rgl import Wines
from mhb.figlib import WIDE, figure

LAMS, CV, SE, E = lasso_cv()
i = int(np.argmin(CV))
j = int(np.flatnonzero(CV <= CV[i] + SE[i]).min())
W = Wines()
P = W.path(LAMS)
assert round(LAMS[i], 5) == 0.00422 and round(CV[i], 3) == 0.422 and round(SE[i], 3) == 0.013
assert round(LAMS[j], 4) == 0.0453 and int((P[i] != 0).sum()) == 10 and int((P[j] != 0).sum()) == 7
assert round(W.test_error(P[i]), 3) == 0.435 and round(W.test_error(P[j]), 3) == 0.434
assert [W.names[k] for k in np.flatnonzero(P[j])] == ["fixed acidity", "volatile acidity", "chlorides",
                                                      "total sulfur dioxide", "pH", "sulphates", "alcohol"]
assert round(CV[0], 2) == 0.66 and (CV + SE).max() < 0.69 and round(CV[i] + SE[i], 3) == 0.435
assert round(LAMS[0], 2) == 0.39 and round(LAMS[-1], 5) == 0.00039

X = -np.log10(LAMS)
ALT = ("The 10-fold cross-validated error of the lasso of the wines against the weight, which falls to the right on "
       "a logarithmic scale from 0.39 to 0.00039. The error falls from 0.66 at the largest weight, flattens near "
       "0.42 and is least, 0.422, at lam = 0.0042, with bars of one standard error, 0.013. A dotted line at 0.435 "
       "meets the curve first at lam = 0.045, the choice of the one standard error rule.")


@figure("c5-msel-cv-curve", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def cv_curve(c):
    x0, x1 = X[0], X[-1] + 0.1
    c.axes(x0, x1, 0.40, 0.70, xlabel=r"\lambda", ylabel=r"\text{CV error}", xticks=[1, 2, 3],
           xticklabels=["10^{-1}", "10^{-2}", "10^{-3}"], yticks=[0.45, 0.5, 0.55, 0.6, 0.65, 0.7],
           origin=(x0, 0.40), zero="", over=0.012)
    for k in range(0, len(X), 4):
        c.path([(X[k], CV[k] - SE[k]), (X[k], CV[k] + SE[k])], color="muted", width=0.6)
    c.path([(x0, CV[i] + SE[i]), (X[-1], CV[i] + SE[i])], color="muted", width=0.6, dash="dotted")
    for k in (i, j):
        c.path([(X[k], 0.40), (X[k], 0.68)], color="muted", width=0.6, dash="dotted")
    c.path(list(zip(X, CV)), color="series1", width=1.0)
    c.point((X[i], CV[i]), color="series1", r=1.8)
    c.point((X[j], CV[j]), color="series2", r=1.8)
    c.text((X[i], 0.68), "min", pos="right", size="footnotesize")
    c.text((X[j], 0.68), "one SE", pos="left", size="footnotesize")
